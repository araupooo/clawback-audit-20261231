# Index
| Case | Claim | Log |
|---|---|---|
| clawback_amount | Amount | logs/run.log:2 |
| issuer_holder | issuer/holder | logs/run.log:3 |
| allow_flag | allow flag | logs/run.log:4 |
| holder_balance | balance | logs/run.log:5 |
| currency_code | currency | logs/run.log:6 |
| no_native | no native | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_clawback.py; sha256sum -c MANIFEST.sha256
