# Virtual Sensor Interface Specification
## SWYNEX Embedded Systems Internship — Task 01: Define Interfaces

### 1. Purpose and scope
This specification defines the data contract for a simulated sensor-monitor input. It uses the supplied fictional practice dataset. It does not describe or control physical hardware.

### 2. Input interface
- **Transport/file formats:** CSV for the supplied practice input; JSON array for the supplied mock input.
- **Encoding:** UTF-8.
- **Record model:** One record represents one sensor reading.
- **Required fields:** `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, `status`.
- **Missing fields/values:** Reject the affected input; do not silently fill, replace, or infer missing values.

### 3. Field contract
| Field | Type | Contract / unit |
|---|---|---|
| `sample_id` | String | Required synthetic identifier. Preserve as text, including leading zeros and hyphens. |
| `timestamp` | String | Required ISO-8601 timestamp. A timezone is required; supplied examples use UTC `Z`. |
| `sensor` | String | Required sensor key. Allowed keys in this interface: `voltage`, `current`, `temperature`. |
| `value` | Number | Required finite numeric reading. Proposed unit by sensor: voltage = volts (V), current = amperes (A), temperature = degrees Celsius (°C). |
| `threshold` | Number | Required finite numeric comparison threshold, using the same unit as `value` for that sensor. |
| `status` | String | Required workflow label. Observed values: `open`, `pending`, `closed`. |

### 4. Proposed sensor-unit mapping
| Sensor key | Proposed unit | Notes |
|---|---|---|
| `voltage` | V | Proposed interface unit; not stated in the supplied dictionary. |
| `current` | A | Proposed interface unit; not stated in the supplied dictionary. |
| `temperature` | °C | Proposed interface unit; not stated in the supplied dictionary. |

**Unit caveat:** The supplied data dictionary describes `value` and `threshold` only as fictional practice values and does not assign physical units. The mapping above is an explicit design assumption for this interface, not a claim about source data or a calibrated physical sensor.

### 5. Validation rules
1. Every record must contain all six required fields.
2. `sample_id` must be a non-empty string.
3. `timestamp` must parse as ISO-8601 and include a timezone.
4. `sensor` must be one of `voltage`, `current`, or `temperature`.
5. `value` and `threshold` must be finite numbers; booleans are not accepted as numbers.
6. `status` must be one of `open`, `pending`, or `closed`.
7. The input must contain at least one record.
8. A failed validation is reported; the program does not silently repair the input.

### 6. Output interface
- On valid input, write a CSV working output with the same six fields and field order.
- On invalid input, report validation errors and do not write a successful output.
- Preserve source values; this task does not calculate alerts or change status values.

### 7. Assumptions and limitations
- The dataset is fictional and synthetic, as described by the task material.
- Units are proposed interface conventions because the supplied dictionary does not specify them.
- No physical sensor, calibration, sampling rate, communication bus, or hardware electrical characteristics are provided.
- Threshold semantics (for example, whether a reading above a threshold is an alarm) are not defined by the task; this implementation therefore does not infer alarm states.
- Only the three sensor names and three status labels found in the supplied practice data are accepted by this implementation.
