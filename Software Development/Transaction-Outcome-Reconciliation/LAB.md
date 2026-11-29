Reconcile daily transaction outcomes
An analyst needs the number of distinct transactions and confirmed incidents by channel. A repeated case update must not count as another transaction.
Setup · Allow 15 minutes. Use Python 3.9 or newer and its standard library. Work in the folder containing main.py and test_main.py. No credentials, external data or paid services are needed.
1. Open main.py and identify the transaction key. Three synthetic transactions enter the fixture. Two case updates refer to the same ID.
2. Run python3 main.py. Expect app (2 transactions, 1 ever confirmed) and branch (1, 0). Count the IDs manually to establish the baseline.
3. Read the SQL from the inner grouping outwards. MAX answers whether a transaction was ever confirmed. LEFT JOIN keeps transactions without an update. A zero means no recorded confirmation.
4. In a disposable copy replace LEFT JOIN with INNER JOIN. Run the tests. The unreviewed transaction should disappear and its test should fail. Restore LEFT JOIN and repeat.
5. Explain why an analyst asking for the latest decision needs timestamps and different SQL. Save the original output and the passing test log.
Acceptance · Run python3 -B -m unittest -v. All four cases should pass. Observed demo output: [('app', 2, 1), ('branch', 1, 0)]
Four checks cover duplicate updates, an unreviewed item, empty input and an earlier confirmation. A deterministic query is adequate. A model would add uncertainty to an exact count.
Cleanup · Close the interpreter and remove the disposable copy. All data were generated locally.
Interview practice · Explain one failure without notes, rebuild the core query or calculation and compare your result with the fixture.
