"""Build the curated dataset in data/ from the summary CSVs.

Usage: python analysis/build_dataset.py [summary_dir] [data_dir]

Input is the output of analysis/export_summary.py. Output is a set of tidy,
documented CSVs (see data/README.md). Timestamps stay in UTC; the daily
summary is bucketed by the plant's local day (America/Chicago).
"""
import os
import sys

import pandas as pd

LOCAL_TZ = "America/Chicago"
LIGHT_ON_W = 15.5


def _hour(series):
    return pd.to_datetime(series + ":00:00Z", utc=True)


def _pivot(sensor, pairs):
    """pairs: {(device, sensor): column_prefix} -> wide hourly frame."""
    out = []
    for (dev, sen), col in pairs.items():
        x = sensor[(sensor.device == dev) & (sensor.sensor == sen)].set_index("hour_utc")
        out.append(x[["av", "mn", "mx"]].rename(columns={
            "av": f"{col}_mean", "mn": f"{col}_min", "mx": f"{col}_max"}))
    return pd.concat(out, axis=1).sort_index()


def build(summary_dir, data_dir):
    os.makedirs(data_dir, exist_ok=True)
    s = pd.read_csv(os.path.join(summary_dir, "sensor_hourly.csv"))
    s["hour_utc"] = _hour(s.hr)

    soil = _pivot(s, {("soil", "moisture"): "moisture_pct", ("soil", "soil_raw"): "soil_raw"})
    env = _pivot(s, {("bme280", "temperature"): "temperature_c",
                     ("bme280", "humidity"): "humidity_pct",
                     ("bme280", "pressure"): "pressure_hpa",
                     ("bh1750", "lux"): "lux"})
    light = _pivot(s, {("grow-light", "power"): "power_w",
                       ("grow-light", "energy_cumulative"): "energy_wh",
                       ("grow-light", "temperature"): "plug_temp_c"})
    light = light[["power_w_mean", "power_w_max", "energy_wh_max", "plug_temp_c_mean"]]
    light = light.rename(columns={"energy_wh_max": "energy_cumulative_wh"})
    light["lit_fraction"] = (light.power_w_mean / LIGHT_ON_W).clip(0, 1)

    st = pd.read_csv(os.path.join(summary_dir, "status_hourly.csv"))
    st["hour_utc"] = _hour(st.hr)
    wr = st[st.device == "wrover"]
    maint = wr[wr.metric == "maintenance"].pivot_table(
        index="hour_utc", columns="status", values="n", aggfunc="sum").fillna(0)
    status = pd.DataFrame(index=maint.index)
    status["maintenance_fraction"] = maint.get("on", 0) / maint.sum(axis=1)
    fsm = wr[wr.metric == "fsm_state"].pivot_table(
        index="hour_utc", columns="status", values="n", aggfunc="sum").fillna(0)
    non_monitor = fsm.drop(columns="monitor", errors="ignore")
    status["fsm_state"] = fsm.idxmax(axis=1).where(non_monitor.sum(axis=1) == 0, non_monitor.idxmax(axis=1) if len(non_monitor.columns) else "monitor")
    ml = wr[wr.metric == "session_ml"].groupby("hour_utc").mx.max()
    status["session_ml_max"] = ml
    ema = wr[wr.metric == "moist_ema"].groupby("hour_utc").agg(mn=("mn", "min"), mx=("mx", "max"))
    status["moist_ema_min"], status["moist_ema_max"] = ema.mn, ema.mx
    reb = st[st.status.str.startswith("reboot")].groupby(["hour_utc", "device"]).n.sum().unstack()
    status["wrover_reboots"] = reb.get("wrover", 0)
    status["shelly_reboots"] = reb.get("grow-light", 0)
    status[["wrover_reboots", "shelly_reboots"]] = status[["wrover_reboots", "shelly_reboots"]].fillna(0).astype(int)
    cloud = st[(st.device == "grow-light") & (st.metric == "cloud_connected")].pivot_table(
        index="hour_utc", columns="status", values="n", aggfunc="sum").fillna(0)
    status["shelly_offline_fraction"] = cloud.get("offline", 0) / cloud.sum(axis=1)

    a = pd.read_csv(os.path.join(summary_dir, "actuator_events.csv"))
    events = a[["ts", "actuator", "action", "value", "source", "run_id"]].rename(columns={"ts": "ts_utc"})

    c = pd.read_csv(os.path.join(summary_dir, "camera_readings.csv"))
    cam = pd.DataFrame({
        "ts_utc": c.ts,
        "frame": c.path.str.rsplit("/", n=1).str[-1],
        "context": c.context.fillna("untagged"),
        "greenness": c.greenness, "green_area": c.green_area, "green_ratio": c.green_ratio,
    })

    runs = pd.read_csv(os.path.join(summary_dir, "runs.csv"))

    def local_day(idx):
        return idx.tz_convert(LOCAL_TZ).strftime("%Y-%m-%d")

    d = pd.DataFrame({
        "soil_moisture_pct_mean": soil.moisture_pct_mean.groupby(local_day(soil.index)).mean(),
        "soil_moisture_pct_min": soil.moisture_pct_min.groupby(local_day(soil.index)).min(),
        "soil_moisture_pct_max": soil.moisture_pct_max.groupby(local_day(soil.index)).max(),
        "temperature_c_mean": env.temperature_c_mean.groupby(local_day(env.index)).mean(),
        "temperature_c_min": env.temperature_c_min.groupby(local_day(env.index)).min(),
        "temperature_c_max": env.temperature_c_max.groupby(local_day(env.index)).max(),
        "humidity_pct_mean": env.humidity_pct_mean.groupby(local_day(env.index)).mean(),
        "lux_max": env.lux_max.groupby(local_day(env.index)).max(),
        "lit_hours": light.lit_fraction.groupby(local_day(light.index)).sum(),
        "light_energy_wh": light.energy_cumulative_wh.groupby(local_day(light.index)).agg(lambda x: x.max() - x.min()),
    })
    sd = local_day(status.index)
    d["maintenance_hours"] = status.maintenance_fraction.groupby(sd).sum()
    d["shelly_reboots"] = status.shelly_reboots.groupby(sd).sum()
    d["wrover_reboots"] = status.wrover_reboots.groupby(sd).sum()
    ct = pd.to_datetime(cam.ts_utc, format="ISO8601", utc=True)
    cam_day = ct.dt.tz_convert(LOCAL_TZ).dt.strftime("%Y-%m-%d")
    for ctx in ("dark", "lit"):
        m = cam.context == ctx
        d[f"green_area_{ctx}_median"] = cam.green_area[m].groupby(cam_day[m]).median()
    d.index.name = "date_local"
    d = d.sort_index().round(3)

    def save(df, name, index=True):
        path = os.path.join(data_dir, name)
        df.round(4).to_csv(path, index=index, date_format="%Y-%m-%dT%H:%M:%SZ")
        print(f"wrote {path} ({len(df)} rows)")

    save(soil, "soil_hourly.csv")
    save(env, "environment_hourly.csv")
    save(light, "grow_light_hourly.csv")
    save(status, "controller_status_hourly.csv")
    save(events, "actuator_events.csv", index=False)
    save(cam, "camera_greenness.csv", index=False)
    save(runs, "listener_runs.csv", index=False)
    save(d, "daily_summary.csv")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "summary",
          sys.argv[2] if len(sys.argv) > 2 else "data")
