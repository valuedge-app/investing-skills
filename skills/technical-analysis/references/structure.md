# Read a price sequence without moving the goalposts

These are reproducible conventions for a research exercise. They are not calibrated trading parameters. Prefer an existing rule if the user has one.

## Define the observation before classifying it

- Use a completed bar series, with timestamps in exchange time, normalized for splits. Check for missing bars, duplicated timestamps, inconsistent high/low fields, session changes and data vendor revisions. Do not mix adjusted closes with raw highs. For futures, identify contract rolls. For round-the-clock assets, document the day boundary.
- For a simple confirmed swing high, use a high strictly above both adjacent highs. A swing low is strictly below both adjacent lows. Recognition occurs at the **following** close. Ties remain unresolved. A bar meeting both criteria gives no within-bar order.
- Compare two confirmed highs and two confirmed lows. Both rising supports an advance. Both falling supports a decline. Higher lows below lower highs indicate compression. Opposite expansion implies wider disagreement. Label an incomplete sequence unresolved.
- Distinguish price direction from the market regime. Run the same test on the relevant sector and broad benchmark. Record volatility separately. A rising stock against falling peers may reflect stock-specific news. If only the stock is supplied, the market regime stays unknown.

## Support, resistance and reversals

1. Mark a prior reaction price and a fixed tolerance selected **before** the test. Justify it with tick size, spread or a fraction of prior typical range. Two separated reactions suggest repeat relevance. Multiple bars in the same encounter count once.
2. A wick through a zone with a close inside is a probe. Define a break here as a completed close beyond the outer edge. For this exercise, the next two closes beyond it confirm persistence. A close back inside or through the original zone within those two bars fails this rule. Otherwise keep the verdict pending. Mirror the logic for downside breaks.
3. Read the candle in context. A close near the high after an advance can indicate buying pressure, but a closing auction or an illiquid last print can do the same. Compare volume with the same session window. Repeated tests may reflect either supply absorption or persistent resistance. Distinguish the paths by subsequent closes and participation.
4. Weekly disagreement with a daily signal is a horizon distinction. Do not average them into one score. A Friday daily breakout can coexist with a lower weekly high. Ask whether the user's thesis requires the weekly high to break.

**Synthetic replay.** Two separate daily peaks near 50 and a predeclared zone 49.80–50.20. Monday high 50.60, close 50.10 is a probe. Tuesday close 50.40 is the first break. Wednesday close 50.05 fails persistence. Thursday close 51 starts a new event. Calling Tuesday a confirmed win uses a future recovery. If Wednesday and Thursday instead close at 50.50 and 50.60, persistence holds, with no information yet on subsequent returns.

**Question for the reviewer.** Would widening the tolerance by one observed spread change the verdict? If yes, flag a fragile boundary. Record both outcomes. Never choose the convention that makes the example work.

## Evidence

[Lo, Mamaysky and Wang](https://ideas.repec.org/p/nbr/nberwo/7613.html) study computational recognition and conditional distributions. [Al Brooks on trends versus ranges](https://www.brookstradingcourse.com/wp-content/uploads/2016/05/Al-Brooks-Webinar-Distinguishing-Strong-Legs-TR-vs-Trends-May-3-2016.pdf) and [Brian Shannon on multiple timeframes](https://alphatrends.net/wp-content/uploads/2018/10/SFO-Book.pdf) offer practitioner perspectives. The confirmation lag, two-close exercise and examples above are original operational choices. Their profitability has not been established.
