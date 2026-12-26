# Dataset

The curated telemetry from the Plant Autonomy Testbed's single grow (one basil plant, June–October 2026). It's built from the hub's `plant.db`. The raw database (616 MB) and the camera JPEGs (229 MB) aren't in git.

Rebuild it with:

```
python analysis/export_summary.py path/to/plant.db summary
python analysis/build_dataset.py summary data
python analysis/make_figures.py data docs/images/results
```

## Coverage

The hub ran a retention job (`plant-retention`, DL-068) that pruned high-rate tables. So the export taken on 2026-10-30 covers different windows per table:

| Data | Window | Notes |
|---|---|---|
| Soil, air, light sensors | 2026-09-30 → 2026-10-30 | Earlier rows had already been deleted by retention |
| Controller and plug status | 2026-10-16 → 2026-10-30 | |
| Actuator events | 2026-06-04 → 2026-10-30 | Complete. Grow-light switching only; pump doses aren't logged in this table |
| Camera greenness | 2026-06-22 → 2026-10-30 | Complete (rows purged as corrupt/test in DL-206 excluded) |

Timestamps are UTC (`…Z`). `daily_summary.csv` uses the plant's local day (America/Chicago). Hourly files hold the min, mean and max of every reading in that UTC hour (sensors sampled about every 2 s to 30 s).

## Files

**`soil_hourly.csv`**: capacitive soil probe.
- `moisture_pct_*`: calibrated moisture, clamped to 0–100.
- `soil_raw_*`: the raw ADC count, unclamped. Higher means drier. Use it to see past the clamp: values below the 100 % anchor mean the soil was wetter than the calibrated "wet" point.

**`environment_hourly.csv`**: BME280 and BH1750.
- `temperature_c_*`, `humidity_pct_*`, `pressure_hpa_*`: air conditions.
- `lux_*`: light at the BH1750. It isn't at canopy height, so treat it as relative, not absolute PAR.

**`grow_light_hourly.csv`**: the Shelly plug.
- `power_w_mean` / `power_w_max`: about 15.5 W when lit.
- `energy_cumulative_wh`: the plug's lifetime energy counter.
- `plug_temp_c_mean`: the plug's internal temperature.
- `lit_fraction`: mean power ÷ 15.5 W, an approximation of the share of the hour the light was on.

**`controller_status_hourly.csv`**: WROVER and Shelly health.
- `maintenance_fraction`: share of samples with maintenance (watering pause) on.
- `fsm_state`: the watering state machine's state; any non-`monitor` state seen in the hour wins.
- `session_ml_max`: the dose session counter.
- `moist_ema_*`: the firmware's smoothed moisture.
- `wrover_reboots` / `shelly_reboots`: count of reboot events.
- `shelly_offline_fraction`: share of samples with the plug's cloud connection down.

**`actuator_events.csv`**: every grow-light on/off.
- `source` tells you who switched it: `HTTP_in` is the Pi photoperiod/capture enforcer, `loopback` is the plug's own schedule, `button` is the physical button, `init` is boot state.

**`camera_greenness.csv`**: one row per top-down camera frame.
- `context`: `dark` frames are the glare-free measurement frames, taken with the grow light held off (DL-199). `lit` frames are taken under the grow light. `untagged` frames predate context tagging (DL-197).
- `greenness`: mean Excess-Green index.
- `green_area`: share of the frame classified as foliage.
- `green_ratio`: green pixels ÷ plant pixels.

**`listener_runs.csv`**: hub listener service runs (start/stop), used to see hub restarts.

**`daily_summary.csv`**: one row per local day, joining the above. `lit_hours` is the sum of hourly `lit_fraction`, so it's approximate. `light_energy_wh` is the day's energy-counter delta. `green_area_{dark,lit}_median` is the daily camera median by frame context. Rows cover the sensor window only (Sep 30 – Oct 30); use `camera_greenness.csv` for the full camera history.

## Caveats

- **The greenness metric is uncalibrated.** Calibrating it on the dark frames was still on the roadmap when the grow ended. Compare trends within one context; never compare across `dark` and `lit`.
- **No watering log here.** Dosing appears only as `session_ml_max` in the 14-day status window. Before that, watering can be inferred only from soil rises.
- **One plant, one run.** Nothing here supports conclusions about basil in general.
