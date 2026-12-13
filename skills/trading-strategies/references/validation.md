# A reproducible validation plan

## Walk-forward validation

Declare the maximum information span of a label, including delayed executions and positions open across a split. Remove training labels whose outcomes overlap the test. Choose a gap sufficient for that purpose, audit actual timestamps and specify how existing inventory carries over. A gap cannot fix features built with future information.

For Python 3.10+ scripts/research.py, one JSON object on standard input:

~~~json
{"mode":"folds","n":16,"train":6,"gap":2,"test":4}
~~~

Zero-based, exclusive ends give training [0,6) then test [8,12), followed by training [4,10) then test [12,16). Refit only on information available by each cutoff. Earlier results may inform later scheduled fits under a previously locked procedure. Never revise the procedure based on the same test windows and retain the original out-of-sample label. Report leftover rows, turnover at boundaries and a final untouched interval. If the input is smaller than one cycle, report the missing evidence.

## Monte Carlo for paired performance

Our test adapts [Politis and Romano’s circular block method](https://statistics.stanford.edu/technical-reports/circular-block-resampling-procedure-stationary-data) to paired differences. It assumes reasonable stability over time. Treat end-to-start adjacency as artificial, especially near breaks. Choose the unit of evidence. Correlated positions on the same date belong in one marked portfolio return. Subtract synchronized benchmark returns period by period. Draw circular blocks of adjacent differences with replacement, preserving pairing and some local dependence. Join blocks until the original length, truncate and record mean spread. Vary block length around plausible dependence horizons and report seed, draws and sensitivity. Do not resample across structural breaks without disclosing the implied regime mixing.

~~~json
{"mode":"bootstrap","returns":[0.02,-0.01,0.04,-0.03,0.02,0.03],"benchmark":[0.01,0,0.03,-0.02,0.01,0.02],"block":2,"draws":2000,"seed":17}
~~~

Spread averages 0.333 percentage points per period. The trial with seed 17 on Python 3.12 produced empirical 5th and 95th nearest-rank percentiles of about 0 and 0.667 percentage points. They describe resampled means conditional on observed blocks. They neither forecast unseen crashes nor correct for selection. Six observations illustrate mechanics only. When every observation beats the benchmark by 1 point, every resample also wins by 1 point. This cannot rule out a shock absent from the data. If strategy selection was adaptive, repeat the entire selection inside properly nested training windows.

## Factor investing or alpha?

Freeze signal definition, lagged availability, breakpoints, sectors, portfolio weights, rebalance dates and transaction costs. Compare top and bottom groups plus an implementable long-only benchmark. Include delistings and borrow feasibility for any short leg. Compare equal-weight to cap-weight and within-sector sorts. Microcap dependence or turnover may erase paper returns.

For matched US data, align strategy excess returns with dated market excess, size and value factor returns. Check units, geography, dates and risk-free basis against [Kenneth French's factor definitions](https://mba.tuck.dartmouth.edu/pages/faculty/Ken.french/Data_Library/f-f_factors.html). Estimate an intercept and slopes from supplied observations only if the sample and variation support inference. Inspect coefficient stability, residual dependence and omitted factors such as momentum. Report uncertainty and avoid causal attribution.

Suppose a hypothetical fitted model has market loading 1.2, size 0.5 and value −0.2. With respective monthly factor returns 2%, 1% and −1%, the factor contribution is 3.1%. A 3.3% strategy excess leaves 0.2 percentage points for intercept plus residual. Calling this one-month remainder persistent alpha is unjustified. A changing beta can make a full-sample fit misleading. Compare predeclared rolling windows. If no factor history is supplied, stop at exposure hypotheses.

**Timing challenge.** [Cliff Asness on factor timing](https://www.aqr.com/Insights/Research/Journal-Article/The-Siren-Song-of-Factor-Timing) questions the strength of simple valuation-based style rotation. Before accepting a rotation signal, compare it to a fixed allocation with similar average value exposure. For example, a switch that adds 0.6 percentage points gross while a static value tilt adds 0.5 has only 0.1 points incremental improvement. If extra turnover costs 0.2 points, the switch trails by 0.1 net. An economically distinct catalyst could justify testing a new rule on fresh observations.
