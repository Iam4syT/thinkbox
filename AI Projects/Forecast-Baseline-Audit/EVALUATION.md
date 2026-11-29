test_improvement_with_a_loss (test_main.ForecastAudit.test_improvement_with_a_loss) ... ok
test_missing_period (test_main.ForecastAudit.test_missing_period) ... ok
test_nonfinite (test_main.ForecastAudit.test_nonfinite) ... ok
test_tie (test_main.ForecastAudit.test_tie) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.002s

OK

Four checks cover mixed performance, a tie, uneven lengths and non-finite input. This evaluates two supplied forecast series. It does not train a model.
