# Investing Skills by ValuEdge

**A company grows earnings by 50%. Its shareholders lose 10%. Where did the return go?**

Use these 16 independent Claude skills to test what a price assumes, find the missing cash in an annual report or replay an investment decision without hindsight. Bring your own numbers, a redacted file or just a question. Every skill includes fictional cases you can use immediately. No ValuEdge account, data feed or external connection is required.

## Try a five-minute review

> Challenge my investment thesis as a committee. A fictional company grows earnings per share from $4 to $6 over five years. The multiple falls from 30 to 18. No dividends. What would have to change for me to break even?

**Worked answer** · The company earned more per share, but the price went from $120 to $108. Earnings grew by a factor of 1.5 and the multiple fell to 0.6 of its former level. Together that gives 0.90, a **10% loss**. The exit multiple must reach 20 at $6 EPS, or earnings need to reach about $6.67 at 18. Before attributing growth to better operations, check whether the share count fell.

Now remove the exit multiple. A useful answer should give the break-even condition and leave realized return open. This is a simple way to see whether a result depends on evidence or an invented assumption.

## Start with one question

|Skill|Try asking|
|---|---|
|[Investing](skills/investing/SKILL.md)|Run an investment committee. Which observation would overturn the strongest case?|
|[Value investing](skills/value-investing/SKILL.md)|Is a 4× earnings multiple a bargain at the top of a steel cycle?|
|[Growth investing](skills/growth-investing/SKILL.md)|Separate acquired growth, dilution and evidence of pricing power.|
|[Stock valuation](skills/stock-valuation/SKILL.md)|Reverse my DCF. How much reinvestment would the price require?|
|[Financial forensics](skills/financial-forensics/SKILL.md)|Sales rose 20% and receivables doubled. Which records should I check?|
|[Technical analysis](skills/technical-analysis/SKILL.md)|Explain what this chart can establish without intraday volume.|
|[Swing trading](skills/swing-trading/SKILL.md)|Stress my breakout setup against a gap through the exit.|
|[Day trading](skills/day-trading/SKILL.md)|Replay an opening range using only information known at 09:38.|
|[Market manipulation](skills/market-manipulation/SKILL.md)|What ordinary mechanisms could explain unusual volume?|
|[Portfolio analysis](skills/portfolio-analysis/SKILL.md)|Bound my exposure to one issuer when only top ETF holdings are known.|
|[Dividend investing](skills/dividend-investing/SKILL.md)|Rebuild payout coverage without special dividends or borrowed cash.|
|[Macro analysis](skills/macro-analysis/SKILL.md)|Which debts actually reprice this year if interest rates rise?|
|[Risk management](skills/risk-management/SKILL.md)|Reconcile ordinary loss and simultaneous gap stress under my stated limits.|
|[Trading strategies](skills/trading-strategies/SKILL.md)|The best of 6,000 tests beat the index. Try to disprove the edge.|
|[Trading psychology](skills/trading-psychology/SKILL.md)|Hide P&L, grade my journal against the written plan, then reveal outcomes.|
|[Investing practice](skills/investing-practice/SKILL.md)|Give me the distributor case one stage at a time. Wait for my answer.|

## Install

**Claude web** · In Plugins choose Add → Upload plugin. For one skill select its individual ZIP containing the named directory and SKILL.md. For all skills select the plugin ZIP with its manifest at the archive root. Review the preview and upload. An archive containing multiple separate ZIPs must be unzipped first. On interfaces with Customize → Skills, choose Create skill → Upload a skill for an individual ZIP. Availability depends on your account and workspace settings. Avoid installing the same skill twice.

**Claude Code** · Copy only the desired skill folder into your personal ~/.claude/skills/ directory or the project’s .claude/skills/ directory. Check for a name collision first. Start a new session and try /investing after installing the standalone investing folder. A bundled plugin may namespace its commands.

**Working from source** · With Python 3.10+ run `python3 build.py` in the repository root to create archives in dist. For tests run `python3 -B -m unittest discover -s tests`. No downloads are needed. The calculators are optional standard-library Python examples. Read their accompanying guides before using them.

## What you get back

Lead with the finding. Show the bridge from input to conclusion. Contrast the best alternative explanation. Record one observation, its publication window and what would change your mind. Save the attached worksheets yourself for the next review. The [source index](SOURCES.md) distinguishes reading from our original exercises.

**Another worked example** · A fictional portfolio holds 10% in Q directly and 60% in a fund with 20% in Q. With the rest in cash that is 22% exposure. A 40% fall in Q costs 8.8 percentage points if everything else is unchanged. Replace cash with an opaque unlevered long-only fund and the exposure becomes a range from 22% to 52%. Ask for the fund’s holdings date before refining it.

## Common questions

**Does this fetch prices or place orders?** No. Provide dated information with currency and units. Without it the skills can still show breakpoints, missing evidence or a practice case.

**Where does my data go?** The package sends and stores no user data. Claude processes your chat and attachments according to your account settings. Redact personal details. The optional calculators operate on supplied inputs. External links open only if you choose to follow them. See [privacy](PRIVACY.md).

**Who publishes this?** [ValuEdge](https://valuedge.app) publishes the collection. If asked for a relevant tool, some skills can mention a ValuEdge product and disclose the affiliation. Web products may require a separate plan. You can decline suggestions and continue with the worksheets.

**Can this tell me what to buy?** It supports education and scenario research. AI can make mistakes. Verify calculations and primary records before relying on them. No personalized investment, legal or tax advice, financial transaction or promised return is provided. See [scope](DISCLOSURE.md).

Version 1.0.0 · [Release notes](CHANGELOG.md) · [Security](SECURITY.md) · [Terms for reuse](LICENSE) · [Support](https://valuedge.app/contact)
