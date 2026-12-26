"""Render the close-out result figures from the curated dataset.

Usage: python analysis/make_figures.py [data_dir] [out_dir]
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

TZ = "America/Chicago"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID, BAND = "#191919", "#666666", "#e6e6e6", "#eeeeee"

plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 150, "font.size": 10,
    "font.family": "DejaVu Sans", "text.color": INK,
    "axes.edgecolor": GRID, "axes.labelcolor": INK2, "axes.titlesize": 12,
    "axes.titleweight": "bold", "axes.titlelocation": "left",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": INK2, "ytick.color": INK2, "lines.linewidth": 2,
})


def _hourly(path, col="hour_utc"):
    df = pd.read_csv(path)
    df[col] = pd.to_datetime(df[col], utc=True).dt.tz_convert(TZ)
    return df.set_index(col)


def _dates(ax, fmt="%b %d", weeks=1):
    ax.xaxis.set_major_formatter(mdates.DateFormatter(fmt, tz=TZ))
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=weeks, tz=TZ))


def _note(fig, text):
    fig.text(0.01, 0.01, text, color=INK2, fontsize=8, ha="left", va="bottom")


def soil(data, out):
    s = _hourly(os.path.join(data, "soil_hourly.csv"))
    st = _hourly(os.path.join(data, "controller_status_hourly.csv"))
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.axhspan(60, 80, color=BAND, zorder=0)
    ax.text(s.index[-1], 79, "watering band 60–80 %", color=INK2, fontsize=8, ha="right", va="top")
    ax.plot(s.index, s.moisture_pct_mean, color=BLUE)
    maint = st[st.maintenance_fraction > 0.5]
    if len(maint):
        t0 = maint.index[0]
        ax.axvspan(t0, s.index[-1], color=ORANGE, alpha=0.10, lw=0)
        ax.annotate("controller rebooted into\nmaintenance: watering off", xy=(t0, 30), xytext=(6, 0),
                    textcoords="offset points", color=INK, fontsize=8, va="center")
    ax.annotate("probe wetter than its calibrated\n\"wet\" point (raw ADC, clamped)",
                xy=(s.index[48], 100), xytext=(s.index[60], 88), color=INK, fontsize=8,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_ylim(0, 105)
    ax.set_ylabel("soil moisture (%)")
    ax.set_title("Soil stayed saturated, then dried out with no watering")
    _dates(ax)
    _note(fig, "Hourly mean, capacitive probe. Sep 30 – Oct 30, 2026 (older rows pruned by retention).")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(out, "soil-moisture.png"))
    plt.close(fig)


def temperature(data, out):
    d = pd.read_csv(os.path.join(data, "daily_summary.csv"), parse_dates=["date_local"]).set_index("date_local")
    d.index = d.index.tz_localize(TZ)
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.fill_between(d.index, d.temperature_c_min, d.temperature_c_max, color=BLUE, alpha=0.15, lw=0)
    ax.plot(d.index, d.temperature_c_mean, color=BLUE)
    ax.axhline(18, color=INK2, lw=1, ls=(0, (4, 3)))
    ax.text(d.index[0], 18.2, "≈18 °C: basil growth slows below this", color=INK2, fontsize=8, va="bottom")
    ax.set_ylabel("air temperature (°C)")
    ax.set_title("A cold spell hit while the soil was still wet")
    _dates(ax)
    _note(fig, "Daily mean (line) and min–max range (band), BME280 next to the plant.")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(os.path.join(out, "air-temperature.png"))
    plt.close(fig)


def greenness(data, out):
    c = pd.read_csv(os.path.join(data, "camera_greenness.csv"))
    c["t"] = pd.to_datetime(c.ts_utc, format="ISO8601", utc=True).dt.tz_convert(TZ)
    c["day"] = c.t.dt.floor("D")
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharex=True)
    for ax, ctx, color, title in [
        (axes[0], "dark", BLUE, "Glare-free frames (grow light off)"),
        (axes[1], "lit", ORANGE, "Frames under the grow light"),
    ]:
        x = c[c.context == ctx].groupby("day").green_area.median()
        ax.plot(x.index, x.values, color=color)
        ax.set_ylim(0, None)
        ax.set_title(title, fontsize=10)
        ax.set_ylabel("green area (share of frame)")
        _dates(ax, weeks=2)
    fig.suptitle("The camera gives conflicting readings on canopy size", x=0.01, ha="left",
                 fontweight="bold", fontsize=12)
    _note(fig, "Daily median green-pixel area. Uncalibrated metric; the two panels are not comparable to each other.")
    fig.tight_layout(rect=(0, 0.04, 1, 0.95))
    fig.savefig(os.path.join(out, "camera-green-area.png"))
    plt.close(fig)


def grow_light(data, out):
    d = pd.read_csv(os.path.join(data, "daily_summary.csv"), parse_dates=["date_local"]).set_index("date_local")
    d.index = d.index.tz_localize(TZ)
    d = d.iloc[:-1]
    e = pd.read_csv(os.path.join(data, "actuator_events.csv"))
    e["t"] = pd.to_datetime(e.ts_utc, utc=True).dt.tz_convert(TZ)
    day = e[(e.actuator == "grow-light") & (e.t.dt.strftime("%Y-%m-%d") == "2026-10-29")].sort_values("t")

    fig, axes = plt.subplots(3, 1, figsize=(9, 7.2), gridspec_kw={"height_ratios": [1.1, 1, 1]})
    ax = axes[0]
    start = pd.Timestamp("2026-10-29", tz=TZ)
    times = [start] + list(day.t) + [start + pd.Timedelta(days=1)]
    vals = [0] + list(day.value) + [day.value.iloc[-1]]
    ax.step(times, vals, where="post", color=AQUA)
    ax.set_yticks([0, 1], ["off", "on"])
    ax.set_ylim(-0.15, 1.25)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=TZ))
    ax.xaxis.set_major_locator(mdates.HourLocator(byhour=range(0, 24, 3), tz=TZ))
    ax.set_title("One day (Oct 29): 12 h on, with five 6-min camera dark windows", fontsize=10)

    axes[1].bar(d.index, d.lit_hours, width=0.7, color=AQUA)
    axes[1].set_ylabel("hours lit")
    axes[1].set_title("Lit hours per day stayed steady (estimated from plug power)", fontsize=10)
    r = d.shelly_reboots.dropna().iloc[1:]
    axes[2].bar(r.index, r.values, width=0.7, color=ORANGE)
    axes[2].set_ylabel("reboots / day")
    axes[2].set_title("…but the smart plug rebooted up to 22 times a day", fontsize=10)
    for ax in axes[1:]:
        _dates(ax)
        ax.set_xlim(d.index[0] - pd.Timedelta(hours=12), d.index[-1] + pd.Timedelta(hours=12))
    fig.suptitle("The light \"flicker\" was the camera schedule, not a fault", x=0.01, ha="left",
                 fontweight="bold", fontsize=12)
    _note(fig, "Shelly plug switching log and power telemetry. Partial first/last days omitted; reboot counts cover Oct 17–29.")
    fig.tight_layout(rect=(0, 0.03, 1, 0.96))
    fig.savefig(os.path.join(out, "grow-light.png"))
    plt.close(fig)


def main(data="data", out="docs/images/results"):
    os.makedirs(out, exist_ok=True)
    for fn in (soil, temperature, greenness, grow_light):
        fn(data, out)
        print("rendered", fn.__name__)


if __name__ == "__main__":
    main(*sys.argv[1:3])
