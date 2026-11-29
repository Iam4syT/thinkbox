test_duplicate_updates (test_main.Reconciliation.test_duplicate_updates) ... ok
test_no_activity (test_main.Reconciliation.test_no_activity) ... ok
test_prior_confirmation (test_main.Reconciliation.test_prior_confirmation) ... ok
test_unreviewed_transaction (test_main.Reconciliation.test_unreviewed_transaction) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK

Four checks cover duplicate updates, an unreviewed item, empty input and an earlier confirmation. A deterministic query is adequate. A model would add uncertainty to an exact count.
