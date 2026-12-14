# Method

The buyer supplies a seven-day forecast, opening units, sales price, cash ceiling and two offers. Each arrival is available before demand on its numbered day. Lost sales do not carry forward. The suggested quantity is the smallest of the gap, capacity and affordable units. Each supplier is evaluated independently. The model compares these fixed-quantity choices with holding stock and does not optimise split orders or order size.

For each day, fill demand up to available stock. Incremental contribution equals additional units sold times selling price less the full replenishment cost. Opening stock cost is common to all choices. Leftover stock has zero terminal credit in this scenario. Freight, taxes, holding costs and returns are excluded. Stress tests delay each offer by its stated days. Ties or a changed leader go to buyer review. No assumed probability or forecast accuracy is built into the results.

Change a copy of case.json to inspect a different demand curve, cash ceiling or delay. Use whole units and integer pence. Evidence is local and synthetic. Human review of quotes, demand assumptions and timing would precede any separate purchase process.
