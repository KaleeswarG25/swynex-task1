# Original-to-Output Diff (Synthetic Data)

Original input : practice-data.csv   (24 records, 5 fields - UNCHANGED)
Working copy   : mock-input.json     (same 24 records, JSON format)
Working output : working-data.json   (validated, one added field: validation_flags)

## Change summary
Only field added: `validation_flags` (array per record).

- Clean records  -> `"validation_flags": []`
- Flagged records -> list such as `["unknown_status"]`

No original value was altered, replaced, or dropped.