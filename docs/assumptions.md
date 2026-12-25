# Assumptions and Decisions

1. The supplied files are treated as fictional practice material, not real client data.
2. `sample_id` is text and is preserved exactly.
3. Timestamps must be ISO-8601 and timezone-aware; the supplied examples use UTC (`Z`).
4. Sensor keys accepted by this implementation are `voltage`, `current`, and `temperature`, matching the supplied practice data.
5. Status labels accepted are `open`, `pending`, and `closed`, matching the supplied practice data.
6. The data dictionary does not specify physical units. For the interface specification only, proposed units are V, A, and °C for voltage, current, and temperature respectively. These are assumptions, not supplied facts.
7. `value` and `threshold` are finite numeric fields and share the same proposed unit for a given sensor.
8. No missing values are automatically replaced.
9. No alarm classification is added because the task does not define threshold comparison semantics or status transitions.
10. A separate working copy is used; files under `data/original/` are preserved unchanged.
