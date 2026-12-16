
# Test Log – Clinic Appointment No-Show Analyzer

| No. | Test Case | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Upload valid CSV (200 records) | CSV uploads successfully | Pass |
| 2 | Preview appointment data | First 10 records displayed | Pass |
| 3 | Check required columns | All required columns present | Pass |
| 4 | Calculate overall no-show rate | Correct percentage displayed | Verify |
| 5 | Analyze weekday no-show rate | Weekday rates displayed | Verify |
| 6 | Analyze time-slot no-show rate | Time-slot rates displayed | Verify |
| 7 | Generate heatmap | Weekday vs time-slot heatmap displayed | Verify |
| 8 | Generate AI insights | Summary and suggestions generated | Pass |
| 9 | Generate three SMS reminders | Exactly 3 reminders generated | Pass |
| 10 | Check SMS character limits | All reminders below 160 characters | Pass |
| 11 | Upload empty CSV | Clear error displayed | Not tested |
| 12 | Upload CSV with missing columns | Missing-column error displayed | Not tested |

## Prompt Improvement

Improvement: Added explicit instructions to generate exactly three SMS reminders, keep each below 160 characters, and avoid medical or patient-specific information.

Retest result: Three reminders generated successfully with character counts of 107, 120, and 117.
