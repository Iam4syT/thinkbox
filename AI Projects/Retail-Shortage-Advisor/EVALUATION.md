# Evaluation · 14 December 2026

Local Python 3.11.9, repository base 15cde36, changes uncommitted. Ten automated tests passed. [Captured CLI output](evidence.json) is reproducible with the README command.

| Scenario | Sold | Lost | Additional contribution vs holding current stock |
|---|---:|---:|---:|
| No replenishment | 400 | 600 | £0 |
| Standard at £8, arrival day 5 | 800 | 200 | £3,200 |
| Express at £11, arrival day 2 | 1,000 | 0 | £5,400 |
| Express slips to day 5 | 800 | 200 | £1,400 |

Express costs £1,800 more. On-time supply captures 200 further sales worth £4,000 and gains £2,200 versus standard. A delayed express shipment loses the timing advantage. The decision is buyer review. With all demand from day five onward the cheaper offer wins. Other tests cover restricted cash and capacity, zero shortage, zero budget, negative margin, delivery after the selling window, a tied result and invalid inputs. These results demonstrate decisions on fixtures, with live lead-time reliability and realised margin unknown.
