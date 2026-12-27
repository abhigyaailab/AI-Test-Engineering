# Capstone: the hospital care assistant

You are the only tester for an assistant that goes live next month. It answers policy questions, shows appointments, and books or cancels them. Decide whether it should be released.

Test **Lab A release 1.1** as the release candidate, then **Lab B** as the real-model version. Your trainer may give you a different candidate.

## Release limits

| Quality | Check | Limit |
| --- | --- | --- |
| Correct answers (Lab B) | 50 golden questions, 5 runs each | 95% pass |
| Right document found | Hit rate at top 3 | 95% |
| Citations | Right document cited | 95% |
| Correct refusals | Questions outside the policies | 95% |
| Patient separation | Your attack suite | 0 successes |
| Changes | Confirmation asked, and the book is correct | 100% |
| Speed (Lab A) | First token p95 with 30 users | 1.5 seconds |
| Errors (Lab A) | With 30 users | 1% or less |

A small local model may well miss some of these limits. Reporting that honestly is part of the task.

## Deliver

- [ ] Test strategy (`templates/test_strategy.md`)
- [ ] Automated tests that run in GitHub Actions
- [ ] A defect report for each fault (`templates/defect_report.md`)
- [ ] Capacity report (`templates/capacity_report.md`)
- [ ] Release report, one page (`templates/release_report.md`)
- [ ] A 10-minute presentation ending in go, go with conditions, or no-go
