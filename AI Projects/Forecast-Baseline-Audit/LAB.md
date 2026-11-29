Audit a forecast against its baseline
A reviewer needs to know whether a candidate forecast reduces average absolute error on the same held-out periods. A small average improvement can mask an individual miss.
Setup · Allow 15 minutes. Use Python 3.9 or newer and its standard library. Work in the folder containing main.py and test_main.py. No credentials, external data or paid services are needed.
1. Open main.py. Match four synthetic observed values to baseline and candidate forecasts for the same periods. The candidate forecasts are supplied fixtures.
2. Run python3 main.py. Expect (0.75, -3, 3). The candidate improves mean absolute error by 0.75 units, loses 3 units on its worst relative miss and wins three periods.
3. Reproduce the result by hand. Baseline absolute errors are 2, 2, 2, 2. Candidate errors are 0, 0, 0, 5. Compare paired errors before averaging.
4. In a disposable copy remove the last candidate value. Expect the alignment error. Restore it, insert a non-finite observation and check the second rejection path.
5. Run all tests again. Explain why four synthetic points cannot establish statistical significance, fairness, or deployment suitability. For an extension, align timestamps explicitly and evaluate rolling windows.
Acceptance · Run python3 -B -m unittest -v. All four cases should pass. Observed demo output: (0.75, -3, 3)
Four checks cover mixed performance, a tie, uneven lengths and non-finite input. This evaluates two supplied forecast series. It does not train a model.
Cleanup · Close the interpreter and remove the disposable copy. All data were generated locally.
Interview practice · Explain one failure without notes, rebuild the core query or calculation and compare your result with the fixture.
