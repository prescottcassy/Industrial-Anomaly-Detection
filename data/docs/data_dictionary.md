# Sensor Descriptions: W2 Dataset

## System overview

- **Equipment monitored:** [e.g., pump, turbine, compressor]
- **Number of sensors:** [N]
- **Sampling rate:** [e.g., 1 Hz, 1 reading/min]
- **Time span:** [start] to [end]
- **Source / citation / license:** [link]
- **Sensor layout:** [optional: diagram or short description of where sensors sit on the equipment]

## Sensor summary

| ID | Name | Measures | Unit | Location | Normal range | Sampling | Missing rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | sensor_01 | Bearing temperature | °C | Drive end | 40-80 | 1 Hz | 0.2% |
| S02 | sensor_02 | Vibration (RMS) | mm/s | Motor housing | 0-10 | 1 Hz | 1.5% |
| S03 | ... | ... | ... | ... | ... | ... | ... |

## Detailed sensor notes

### S01: sensor_01

- **Physical quantity:** Bearing temperature
- **Sensor type:** [thermocouple / RTD / accelerometer / pressure transducer]
- **Location:** [component and position]
- **Unit and scale:** °C
- **Normal operating range:** 40-80
- **Physical limits / alarm thresholds:** warning at 90, critical at 110
- **Data type:** float
- **Missing value encoding:** NaN
- **Observed stats:** mean [ ], std [ ], min [ ], max [ ]
- **Behavior:** [e.g., slow drift, periodic with load cycle, noisy]
- **Relationship to other sensors:** [e.g., correlated with S04 (coolant flow), lags S02 by ~5 min]
- **Known issues:** [dropouts, stuck values, calibration events, outliers that are not anomalies]
- **Anomaly relevance:** [e.g., rising trend precedes bearing failure; key predictive feature]
- **Preprocessing applied:** [e.g., interpolated gaps < 5 samples, standardized]

### S02: sensor_02

(repeat the same block)

## Sensor groups (optional)

| Group | Sensors | Why grouped |
| --- | --- | --- |
| Thermal | S01, S05, S09 | Temperature channels, tend to move together |
| Mechanical | S02, S03 | Vibration channels |

## Cross-sensor notes

- **Highly correlated pairs:** S01-S05 (r = 0.93), candidates for dropping or combining
- **Constant / near-zero variance sensors:** [list and whether you removed them]
- **Sensors excluded from the model and why:** [list]

## Fault / anomaly context

- **Anomaly types present:** [e.g., bearing wear, overheating, sensor fault]
- **Which sensors respond to which fault:** [mapping]
- **Label source:** [expert-annotated, rule-based, run-to-failure]
