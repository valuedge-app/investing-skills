# What counts as failure?

Define an absorbing floor such as a minimum cash reserve, loss mandate or margin trigger. Ask whether withdrawals, deposits, margin changes, trading interruptions and forced reductions are possible. Separate path-dependent drawdown from return since inception.

**Recovery.** A drop d from a running peak requires d/(1−d) on the remaining base. At −40%, $100 becomes $60 and needs +66.67%. A complete wipeout has no finite recovery rate. If exactly fraction f of remaining equity is lost each time, k losses leave (1−f)^k of initial wealth. With f = 10%, three losses leave 72.9%. A fixed $10 on $100 instead leaves $70. Gaps invalidate both simplified assumptions.

**Finite ruin.** For an illustrative even-money walk with independent outcomes, constant probabilities, fixed one-unit stakes and no fees, let the starting number of units represent distance above the floor. Move surviving mass up one unit with p, down one with 1−p. Keep all mass touching zero there, even if later outcomes could have restored the account. The cumulative mass is the conditional probability of crossing by the stated horizon. With two units over four fair trials, LL, WLLL and LWLL account for 1/4 + 1/16 + 1/16 = 37.5%. The probability of finishing below the floor in a walk that allows borrowing is a different question.

~~~json
{"mode":"ruin","start_units":2,"steps":4,"p":0.5}
~~~

**Growth criterion.** For a repeated two-outcome bet winning b times stake or losing one stake, expected units are pb − (1−p). Differentiating p log(1+bf)+(1−p) log(1−f) yields f = p − (1−p)/b for interior optima. This application draws on [Kelly's 1956 log-growth criterion](https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1956.tb03809.x). A nonpositive diagnostic implies zero positive stake under this simplified objective, without establishing an opposite trade.

~~~json
{"mode":"binary","p":0.55,"payoff":1}
~~~

At 55% fair-payoff wins the formula yields 10%. At 49% it yields −2%. These inputs are invented for sensitivity, never estimates. Even a smaller fraction can be hazardous with dependence or an unbounded loss. Do not translate this number to a suggested position.

Use scripts/risk.py with Python 3.10+ and a single plain JSON object on standard input. If payoffs vary, losing streaks cluster or a stop can gap, leave these simple probabilities out of the conclusion. Instead show sequences that would breach the floor, costs included. Ask which assumption changes after the first loss.
