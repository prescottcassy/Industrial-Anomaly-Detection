# 3W Dataset Data Dictionary

This dictionary describes the fields and event metadata defined by the 3W
Dataset configuration.

## Dataset metadata

| Property | Value |
| --- | --- |
| Dataset version | 2.0.0 |
| Parquet file extension | `.parquet` |
| Parquet engine | `pyarrow` |
| Parquet compression | `brotli` |

## Parquet fields

| Field | Description | Unit / values |
| --- | --- | --- |
| `timestamp` | Instant at which the observation was generated. | — |
| `ABER-CKGL` | Opening of the GLCK (gas lift choke). | % |
| `ABER-CKP` | Opening of the PCK (production choke). | % |
| `ESTADO-DHSV` | State of the DHSV (downhole safety valve). | 0, 0.5, or 1 |
| `ESTADO-M1` | State of the PMV (production master valve). | 0, 0.5, or 1 |
| `ESTADO-M2` | State of the AMV (annulus master valve). | 0, 0.5, or 1 |
| `ESTADO-PXO` | State of the PXO (pig-crossover) valve. | 0, 0.5, or 1 |
| `ESTADO-SDV-GL` | State of the gas lift SDV (shutdown valve). | 0, 0.5, or 1 |
| `ESTADO-SDV-P` | State of the production SDV (shutdown valve). | 0, 0.5, or 1 |
| `ESTADO-W1` | State of the PWV (production wing valve). | 0, 0.5, or 1 |
| `ESTADO-W2` | State of the AWV (annulus wing valve). | 0, 0.5, or 1 |
| `ESTADO-XO` | State of the XO (crossover) valve. | 0, 0.5, or 1 |
| `P-ANULAR` | Pressure in the well annulus. | Pa |
| `P-JUS-BS` | Downstream pressure of the SP (service pump). | Pa |
| `P-JUS-CKGL` | Downstream pressure of the GLCK (gas lift choke). | Pa |
| `P-JUS-CKP` | Downstream pressure of the PCK (production choke). | Pa |
| `P-MON-CKGL` | Upstream pressure of the GLCK (gas lift choke). | Pa |
| `P-MON-CKP` | Upstream pressure of the PCK (production choke). | Pa |
| `P-MON-SDV-P` | Upstream pressure of the production SDV (shutdown valve). | Pa |
| `P-PDG` | Downhole pressure at the PDG (permanent downhole gauge). | Pa |
| `PT-P` | Subsea Xmas-tree pressure downstream of the PWV (production wing valve) in the production line. | Pa |
| `P-TPT` | Subsea Xmas-tree pressure at the TPT (temperature and pressure transducer). | Pa |
| `QBS` | Flow rate at the SP (service pump). | m³/s |
| `QGL` | Gas lift flow rate. | m³/s |
| `T-JUS-CKP` | Downstream temperature of the PCK (production choke). | °C |
| `T-MON-CKP` | Upstream temperature of the PCK (production choke). | °C |
| `T-PDG` | Downhole temperature at the PDG (permanent downhole gauge). | °C |
| `T-TPT` | Subsea Xmas-tree temperature at the TPT (temperature and pressure transducer). | °C |
| `class` | Label of the observation. | See [event labels](#event-types-and-labels). |
| `state` | Well operational status. | Values are not specified in this configuration. |

## Event types and labels

`class` labels correspond to the event types below. A transient event label is
the event's label plus the configured transient offset of 100.

| Event name | Label | Description | Transient |
| --- | ---: | --- | --- |
| `NORMAL` | 0 | Normal Operation | No |
| `ABRUPT_INCREASE_OF_BSW` | 1 | Abrupt Increase of BSW | Yes |
| `SPURIOUS_CLOSURE_OF_DHSV` | 2 | Spurious Closure of DHSV | Yes |
| `SEVERE_SLUGGING` | 3 | Severe Slugging | No |
| `FLOW_INSTABILITY` | 4 | Flow Instability | No |
| `RAPID_PRODUCTIVITY_LOSS` | 5 | Rapid Productivity Loss | Yes |
| `QUICK_RESTRICTION_IN_PCK` | 6 | Quick Restriction in PCK | Yes |
| `SCALING_IN_PCK` | 7 | Scaling in PCK | Yes |
| `HYDRATE_IN_PRODUCTION_LINE` | 8 | Hydrate in Production Line | Yes |
| `HYDRATE_IN_SERVICE_LINE` | 9 | Hydrate in Service Line | Yes |

For `SPURIOUS_CLOSURE_OF_DHSV`, the configured `WINDOW` is 180 and `STEP` is
15. The configuration does not specify their units.

The configuration also sets `EXTRA_INSTANCES_TRAINING` to `-1`, for simulated
and hand-drawn instances.
