# Replaying a decision without hindsight

Original ValuEdge exercises. Research anchors describe groups or experimental effects. They do not diagnose a specific individual.

## The two envelopes

First record the information available before the choice and the alternatives actually feasible. Seal the outcome column. If the result was already revealed, describe the audit as retrospective and ask a second reviewer to grade a redacted version. This control is motivated by [Baron & Hershey on outcome bias](https://pubmed.ncbi.nlm.nih.gov/3367280/). The following protocol is our implementation.

|Process evidence|Positive outcome|Negative outcome|
|---|---|---|
|Plan coherent and followed|Record what was repeatable, check whether a windfall dominated|Check model assumptions against comparable losses before changing the rule|
|Clear breach|Log the reward for a bad habit. Rehearse the compliant alternative|Isolate incremental damage from the loss that would still have happened|
|Plan absent or inconsistent|Do not reconstruct skill from the win|Do not reconstruct poor discipline from the loss|

A coherent plan specifies conditions under which it should be retired. Following a broken rule can be excellent execution and poor research. A market halt can make a written exit impossible. Treat feasibility as a separate finding.

## Worked execution audit

Fictional long, all amounts USD. At 09:40 an order for 100 shares at 40 with an exit trigger at 39 risks 100 before costs and gaps. Actual fill 40.10 on 150 shares. Trigger unchanged. Exit at 38.80 during a fast decline, fees 3. Net result = 150 × (38.80 − 40.10) − 3 = −198 or −1.98 planned R. A reconciled bridge is:

|Increment|Loss|Cumulative|
|---|---:|---:|
|Original point of risk on 100|100|100|
|Extra 50 at original risk|50|150|
|Adverse entry on all 150|15|165|
|Exit shortfall on all 150|30|195|
|Fees|3|198|

This bridge assigns interaction terms to fills by convention. It cannot prove what a smaller order would have filled at. Check order amendments, contemporaneous spread, stop type and prints. If 40 was a hard buy limit, a 40.10 fill on that order is inconsistent. Resolve the mismatch before inferring slippage. A gap through 39 with no trading there undermines a claim that 39 was attainable.

## Pattern review

Choose the unit before counting. Combine partial fills into a parent decision. Include skipped signals for selection questions. Use only completed observation windows and retain open trades separately.

Fictional log of 28 subsequent eligible decisions. Four size breaches among eight decisions following a loss, three among twenty others. Rates 50% and 15%, spread 35 percentage points. Split by setup before blaming the prior loss. If all eight came during news, the effect may be news exposure. Group same-session decisions together for inference. Report counts, not a projected success probability. If no eligible comparison exists, mark the contrast unidentifiable.

Test a procedural change on the next ten eligible decisions in simulation. Rehearse writing the planned quantity and invalidation before revealing P&L. Track breaches divided by all eligible decisions and omitted logs separately. Stop if the checklist hides urgent execution constraints. A short pilot tests usability, not profitability.

## Bias interviews

|Hypothesis|Question or check|Competing explanation|
|---|---|---|
|Disposition effect|At sale dates compare realized gains divided by realized plus available paper gains with the analogous loss fraction. Keep lot method, opportunity count, breakevens and weighting explicit.|Tax timing, rebalancing, forced sales, changed expected cash flows. A closed-trades file alone is insufficient.|
|Anchoring|Rebuild the thesis with cost basis hidden. Which operating fact moves the range?|Taxes and contractual constraints can make basis economically relevant.|
|Mental accounting|Combine overlapping risk across accounts. Does an apparent gain change the exposure budget?|Different liabilities can justify different horizons.|
|Confirmation|Write one observation that would favor a rival thesis before reading the call.|Evidence may truly be asymmetric. Do not manufacture equal weights.|
|Recency or revenge|Compare decision latency and size after wins, losses and neutral events conditional on setup.|A volatility targeting rule can change size mechanically.|
|FOMO|Was the entry criterion written before the move? Log missed opportunities as well as chases.|A systematic breakout requires price strength.|
|Overconfidence|Compare turnover and net returns at equivalent exposure. Separate forecast confidence from order size.|Cash needs or changed mandates may cause turnover.|

Example for the first row. Five gains realized and fifteen comparable paper gains give 25%. Two losses realized and eighteen paper losses give 10%. This is a descriptive difference. Include holdings visible on the same sale dates and consistent reference prices, not the ending portfolio. Do not use the difference as a psychological score.

## Longer decisions

Freeze the original dividend, operating margin or customer retention forecast, period, public reporting lag and rival thesis. At review, split forecast misses from discount-rate changes. For ten observations in the same sector, explain shared exposure before counting independent errors. For a binary event with a genuine prior probability p and outcome y, the squared probability error is (p−y)². A 0.7 forecast scores 0.09 on occurrence or 0.49 otherwise. Average over a consistent event class and compare to a frozen base rate. One event cannot establish calibration. Never add probabilities in hindsight.

## Evidence and reading

- [Odean, realization patterns](https://faculty.haas.berkeley.edu/odean/papers/disposition/disposit.pdf) motivates opportunity denominators. Do not export the sample result as a universal rule.
- [Barber and Odean, trading frequency](https://faculty.haas.berkeley.edu/odean/papers/returns/Returns.html) motivates checking net performance after trading costs. Association alone cannot explain one account.
- [Kahneman, Nobel lecture](https://www.nobelprize.org/uploads/2018/06/kahnemann-lecture.pdf) and [Thaler, mental accounting](https://www.nobelprize.org/uploads/2018/06/press-43.pdf) inform the interview. A bias label is a hypothesis.
- [Mark Douglas, Trading in the Zone, publisher overview](https://www.penguinrandomhouse.com/books/350665/trading-in-the-zone-by-mark-douglas/) is practitioner reading on uncertainty. A useful exercise is to precommit to process criteria before seeing a streak. No causal performance claim follows.
