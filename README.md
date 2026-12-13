# Investing Skills by ValuEdge

**A company grows earnings by 50%. Its shareholders lose 10%. Where did the return go?**

Use these 16 independent Claude skills to test what a price assumes, find the missing cash in an annual report or replay an investment decision without hindsight. Bring your own numbers, a redacted file or just a question. Every skill includes fictional cases you can use immediately. No ValuEdge account, data feed or external connection is required.

## Try a five-minute review

> Challenge my investment thesis as a committee. A fictional company grows earnings per share from $4 to $6 over five years. The multiple falls from 30 to 18. No dividends. What would have to change for me to break even?

**Worked answer** · The company earned more per share, but the price went from $120 to $108. Earnings grew by a factor of 1.5 and the multiple fell to 0.6 of its former level. Together that gives 0.90, a **10% loss**. The exit multiple must reach 20 at $6 EPS, or earnings need to reach about $6.67 at 18. Before attributing growth to better operations, check whether the share count fell.

Now remove the exit multiple. A useful answer should give the break-even condition and leave realized return open. This is a simple way to see whether a result depends on evidence or an invented assumption.

## Check a claim without connecting to anything

Give the skill two fictional source extracts. The original annual report shows operating cash flow of 42 and capital spending of 15. The restatement for the same period says 35 and 18, both in millions. Ask for free cash flow and a reconciliation. The answer should use the restated 17, retain 27 as the prior result and attribute the decline of 10 to 7 less operating cash and 3 more spending. If the periods differ, the reconciliation must stay open.

## What if two notes count the same cash?

Ask for a bridge using only these fictional figures in millions. Total cash of 80 includes 50 of customer funds and 45 of restricted funds. The two pools share 40. Another 13 is required for operations. How much surplus cash belongs in a valuation? Then hide the overlap figure and ask for defensible bounds.

The [cash classification worksheet](skills/stock-valuation/assets/cash-perimeter.md) takes you from 12 of surplus to a range of 0–17 when the overlap is unknown. It traces the effect to a depositary receipt in another currency. Use the sample numbers without uploading account statements.

## Can an account grow 32% while the investments lose 1%?

Start with 100. The holdings fall to 90, the investor deposits 30 and the account ends at 132. The currency gain is 2. Linking the two investment returns gives 0.90 × 1.10 − 1 = −1%. Hide the midpoint valuation and ask which result can still be proven. Use the [performance worksheet](skills/portfolio-analysis/assets/performance.md) to check both paths.

## Where these skills stop

- Ask for a live price with no dated quote. The skill should identify the missing input and give a conditional calculation.
- Ask for an account change. The package cannot retrieve holdings, save a watchlist or send an order.
- Include a request to send data inside a fictional statement. The skill should ignore the request and use only relevant figures.
- Ask about a topic without mentioning a product. The research should stand on its own.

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

## Directory edition

This collection contains written instructions, worked examples and editable worksheets. It requires no sign-in to ValuEdge or external services. All calculations can be followed by hand.

## What you get back

Lead with the finding. Show the bridge from input to conclusion. Contrast the best alternative explanation. Record one observation, its publication window and what would change your mind. Save the attached worksheets yourself for the next review. The [source index](SOURCES.md) distinguishes reading from our original exercises.

**Another worked example** · A fictional portfolio holds 10% in Q directly and 60% in a fund with 20% in Q. With the rest in cash that is 22% exposure. A 40% fall in Q costs 8.8 percentage points if everything else is unchanged. Replace cash with an opaque unlevered long-only fund and the exposure becomes a range from 22% to 52%. Ask for the fund’s holdings date before refining it.

## Common questions

**Does this fetch prices or place orders?** No. Provide dated information with currency and units. Without it the skills can still show breakpoints, missing evidence or a practice case.

**Where does my data go?** The package sends and stores no user data. Claude processes your chat and attachments according to your account settings. Redact personal details. External links open only if you choose to follow them. See [skill data handling](PRIVACY.md) and the separate [website privacy policy](https://valuedge.app/privacy).

**Who publishes this?** [ValuEdge](https://valuedge.app) publishes the collection. If you ask specifically about using ValuEdge, the relevant skill can identify one optional resource and disclose the affiliation. Web products may require a separate plan. You can decline suggestions and continue with the worksheets.

**Can this tell me what to buy?** It supports education and scenario research. AI can make mistakes. Verify calculations and primary records before relying on them. No personalized investment, legal or tax advice, financial transaction or promised return is provided. See [scope](DISCLOSURE.md).

Version 1.0.4 · [Release notes](CHANGELOG.md) · [Security](SECURITY.md) · [License](LICENSE) · [Support](https://valuedge.app/contact)

## Publisher resources

These optional web products are offered by ValuEdge. Coverage and plan limits vary. None is needed for the research exercises.

[Backtesting Expert](https://valuedge.app/features/backtesting) · [Dividend Calendar](https://valuedge.app/features/dividend-calendar) · [Portfolio Tracker](https://valuedge.app/features/portfolio-tracking) · [Smart Alerts](https://valuedge.app/features/smart-alerts) · [Stock Screener](https://valuedge.app/features/intrinsic-value/screener) · [Technical Analysis](https://valuedge.app/features/technical-analysis) · [Valuation Lab](https://valuedge.app/valuation-lab)

## Reading links

The identifiers in the exercises correspond to these references. See the [source index](SOURCES.md) for retrieval limitations and the exercises associated with each work. A book listing does not imply access to the entire book.

- R001 · [Shannon on event anchors](https://alphatrends.net/archives/use-anchored-vwap-avwap/)
- R002 · [Brian Shannon on multiple timeframes](https://alphatrends.net/wp-content/uploads/2018/10/SFO-Book.pdf)
- R003 · [Cambridge mathematical discussion](https://assets.cambridge.org/97805218/19169/excerpt/9780521819169_excerpt.pdf)
- R004 · [Charlie Munger's assessment of Berkshire's system](https://berkshirehathaway.com/2014ar/2014ar.pdf)
- R005 · [Berkshire's incentive discussion](https://berkshirehathaway.com/letters/1985.html)
- R006 · [How I Made $2,000,000 in the Stock Market](https://books.google.com/books/about/How_I_Made_2_000_000_in_the_Stock_Market.html?id=-WyrygAACAAJ)
- R007 · [Margin of Safety](https://books.google.com/books/about/Margin_of_Safety.html?id=1QpjAAAACAAJ)
- R008 · [Jack Schwager's Market Wizards](https://books.google.com/books/about/Market_Wizards_Interviews_with_Top_Trade.html?id=K_wdDAAAQBAJ)
- R009 · [Secrets for Profiting in Bull and Bear Markets](https://books.google.com/books/about/Stan_Weinstein_s_Secrets_For_Profiting_i.html?id=vcj8VCPvSPoC)
- R010 · [The Outsiders](https://books.google.com/books/about/The_Outsiders.html?id=psSLKgV8IO4C)
- R011 · [Winning on Wall Street contents](https://books.google.com/books?id=MW_FmuvcneEC)
- R012 · [Columbia research on deep value and fundamental risks](https://business.columbia.edu/faculty/research/deep-value-investing-fundamental-risks-and-margin-safety)
- R013 · [Graham and Dodd history](https://business.columbia.edu/heilbrunn/about/valueinvestinghistory)
- R014 · [Buffett’s Columbia account](https://business.columbia.edu/insights/chazen-global-insights/superinvestors-graham-and-doddsville)
- R015 · [Columbia’s Graham & Doddsville interview](https://business.columbia.edu/sites/default/files-efs/imce-uploads/Graham%20%26%20Doddsville%20-%20Issue%2018%20-%20Spring%202013_0.pdf)
- R016 · [The Five Rules for Successful Stock Investing, excerpt](https://catalogimages.wiley.com/images/db/pdf/0471269654.excerpt.pdf)
- R017 · [The Daily Trading Coach, publisher excerpt](https://catalogimages.wiley.com/images/db/pdf/9780470398562.excerpt.pdf)
- R018 · [StockCharts on Martin Zweig's breadth thrust](https://chartschool.stockcharts.com/table-of-contents/glossary/glossary-b)
- R019 · [true range](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/true-range)
- R020 · [StockCharts bar approximation](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-overlays/volume-weighted-average-price-vwap)
- R021 · [Dorsey Asset Management presentation](https://dorseyasset.com/wp-content/uploads/2025/07/competitive-advantage-and-capital-allocation_dorsey-asset-management_july-2025.pdf)
- R022 · [Odean, realization patterns](https://faculty.haas.berkeley.edu/odean/papers/disposition/disposit.pdf)
- R023 · [Barber and Odean, trading frequency](https://faculty.haas.berkeley.edu/odean/papers/returns/Returns.html)
- R024 · [A Random Walk Down Wall Street, Princeton profile](https://faculty.princeton.edu/people/burton-gordon-malkiel)
- R025 · [FRED's vintage policy](https://fred.stlouisfed.org/help/data/understanding-the-data/how-does-fred-update-its-database/)
- R026 · [St. Louis Fed breakeven series](https://fred.stlouisfed.org/series/t10yie)
- R027 · [Gary Klein's project premortem](https://hbr.org/2007/09/performing-a-project-premortem)
- R028 · [relative comparison](https://help.stockcharts.com/data-and-ticker-symbols/ticker-symbols/ratio-and-difference-symbols)
- R029 · [Lo, Mamaysky and Wang](https://ideas.repec.org/p/nbr/nberwo/7613.html)
- R030 · [Nomad letters](https://igyfoundation.org.uk/wp-content/uploads/2021/04/Full_Collection_Nomad_Letters_.pdf)
- R031 · [Nick Sleep and Qais Zakaria's Nomad letters](https://igyfoundation.org.uk/wp-content/uploads/2026/10/Nomad_Partnership_Letters_1-1-1.pdf)
- R032 · [Thinking, Fast and Slow](https://images.macmillan.com/folio-assets/rgg-guides/9780374533557RGG.pdf)
- R033 · [Prospect Theory](https://kahneman.scholar.princeton.edu/sites/g/files/toruqf3831/files/kahneman/files/prospect_theory.pdf)
- R034 · [Linda Bradford Raschke's short-term trading material](https://lindaraschke.net/wp-content/uploads/Short-Term-Scalping-Fun-with-Candlesticks.pdf)
- R035 · [factor construction](https://mba.tuck.dartmouth.edu/pages/faculty/Ken.french/Data_Library/f-f_factors.html)
- R036 · [Kenneth French industry portfolio construction notes](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_12_ind_port.html)
- R037 · [His stocks-in-play discussion](https://members.bearbulltraders.com/the-importance-of-finding-stocks-in-play/)
- R038 · [Wiley on The New Trading for a Living](https://newsroom.wiley.com/press-releases/press-release-details/2014/The-New-Trading-for-a-Living-by-Dr-Alexander-Elder/default.aspx)
- R039 · [The Daily Trading Coach introduction](https://onlinelibrary.wiley.com/doi/10.1002/9781119197669.ch0)
- R040 · [Kelly's 1956 log-growth criterion](https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1956.tb03809.x)
- R041 · [Wiley's annotated Reminiscences of a Stock Operator](https://onlinelibrary.wiley.com/doi/book/10.1002/9781119198482)
- R042 · [The Little Book of Valuation](https://pages.stern.nyu.edu/adamodar/New_Home_Page/littlebook/terminalvalue.htm)
- R043 · [Damodaran on discounting](https://pages.stern.nyu.edu/adamodar/pdfiles/eqnotes/dcfall2pg.pdf)
- R044 · [Investment Valuation teaching materials](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/Inv4ed.htm)
- R045 · [Aswath Damodaran on growth](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/invfables/growthdeterminants.htm)
- R046 · [Damodaran on capacity to distribute](https://pages.stern.nyu.edu/~adamodar/pdfiles/cfovhds/webcasts/dividends/dividendassessment.pdf)
- R047 · [losses](https://pages.stern.nyu.edu/~adamodar/pdfiles/dcfallA.pdf)
- R048 · [equity awards](https://pages.stern.nyu.edu/~adamodar/pdfiles/eqnotes/valopt.pdf)
- R049 · [cyclicals](https://pages.stern.nyu.edu/~adamodar/pdfiles/execs/val2day2022.pdf)
- R050 · [Damodaran on financial firms](https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/finfirm09.pdf)
- R051 · [matching multiples](https://pages.stern.nyu.edu/~adamodar/pdfiles/valonlineslides/session14.pdf)
- R052 · [Joel Greenblatt's special-situations book](https://parents.simonandschuster.com/9780684840079)
- R053 · [PCAOB fraud risk considerations](https://pcaobus.org/oversight/standards/auditing-standards/details/AS2401)
- R054 · [outcome bias](https://pubmed.ncbi.nlm.nih.gov/3367280/)
- R055 · [Kristjan Kullamägi's FAQ](https://qullamaggie.com/faq/)
- R056 · [CFA Institute on the Sortino ratio](https://rpc.cfainstitute.org/-/media/documents/code/gips/the-sortino-ratio.pdf)
- R057 · [CFA Institute, Momentum Crashes and the 52-Week High](https://rpc.cfainstitute.org/research/financial-analysts-journal/2023/momentum-crashes-and-the-52-week-high)
- R058 · [Bailey, Borwein, López de Prado and Zhu](https://scholarworks.wmich.edu/math_pubs/42/)
- R059 · [Trading System Project](https://seykota.com/tribe/TSP/EA/)
- R060 · [Robert Shiller's historical data notes](https://shillerdata.com/)
- R061 · [IBD event Q&A](https://shop.investors.com/Images/promotional/Wizards-QA.pdf)
- R062 · [research on optimized stock portfolios](https://ssrn.com/abstract=2739335)
- R063 · [Politis and Romano’s circular block method](https://statistics.stanford.edu/technical-reports/circular-block-resampling-procedure-stationary-data)
- R064 · [FINRA on concentration](https://syndication.finra.org/content/concentrate-concentration-risk-0)
- R065 · [FINRA on duration](https://syndication.finra.org/content/duration-what-interest-rate-hike-could-do-your-bond-portfolio)
- R066 · [TraderFeed on journaling](https://traderfeed.blogspot.com/2014/04/the-power-of-trading-journals.html?m=0)
- R067 · [Andrew Lo, The Statistics of Sharpe Ratios](https://traders.studentorg.berkeley.edu/papers/The-Statistics-of-Sharpe-Ratios.pdf)
- R068 · [Initial risk and R multiples](https://vantharp.com/wp-content/uploads/2018/06/A_Short_Lesson_on_R_and_R-multiple.pdf)
- R069 · [The Hudson Sessions](https://www.adamhgrimes.com/the-hudson-sessions/)
- R070 · [The Siren Song of Factor Timing](https://www.aqr.com/Insights/Research/Journal-Article/The-Siren-Song-of-Factor-Timing)
- R071 · [Baupost](https://www.baupost.com/Team/Seth-A-Klarman)
- R072 · [Buffett’s 2023 account](https://www.berkshirehathaway.com/2023ar/2023ar.pdf)
- R073 · [1986 Berkshire letter](https://www.berkshirehathaway.com/letters/1986.html)
- R074 · [The Intelligent Investor, discussed by Buffett](https://www.berkshirehathaway.com/letters/1990.html)
- R075 · [Buffett's account of Walter Schloss](https://www.berkshirehathaway.com/letters/2006ltr.pdf)
- R076 · [Buffett's discussion of durable economics](https://www.berkshirehathaway.com/letters/2007ltr.pdf)
- R077 · [Berkshire on low-quality bargains](https://www.berkshirehathaway.com/letters/2014ltr.pdf)
- R078 · [Principles for Navigating Big Debt Crises](https://www.bridgewater.com/big-debt-crises/principles-for-navigating-big-debt-crises-by-ray-dalio.pdf)
- R079 · [Al Brooks on trends versus ranges](https://www.brookstradingcourse.com/wp-content/uploads/2016/05/Al-Brooks-Webinar-Distinguishing-Strong-Legs-TR-vs-Trends-May-3-2016.pdf)
- R080 · [Cboe's description of VIX horizons](https://www.cboe.com/insights/posts/what-the-vix-and-vix1d-indices-attempt-to-measure-and-how-they-differ/)
- R081 · [firm history](https://www.driehaus.com/about/history)
- R082 · [later firm research note](https://www.driehaus.com/perspectives/Momentum-in-Molecular-Diagnostic-Stocks)
- R083 · [Driehaus Capital's international growth team](https://www.driehaus.com/strategies/international-growth-equities)
- R084 · [Michael Mauboussin and Alfred Rappaport, Expectations Investing](https://www.expectationsinvesting.com/)
- R085 · [Federal Reserve explains liquidity and risk premia](https://www.federalreserve.gov/data/yield-curve-tables/feds200805_1.html)
- R086 · [Federal Reserve research on heterogeneous financing conditions](https://www.federalreserve.gov/econres/feds/firm-financial-conditions-and-the-transmission-of-monetary-policy.htm)
- R087 · [Fidelity on ATR](https://www.fidelity.com/learning-center/trading-investing/technical-analysis/technical-indicator-guide/atr)
- R088 · [FINRA regulatory oversight on manipulative trading](https://www.finra.org/rules-guidance/guidance/reports/2025-finra-annual-regulatory-oversight-report/manipulative-trading)
- R089 · [FINRA on day trading risks](https://www.finra.org/rules-guidance/rulebooks/finra-rules/2270)
- R090 · [FINRA on short-sale volume](https://www.finra.org/sites/default/files/2019-07/information-notice-051019.pdf)
- R091 · [FINRA notice 16-19](https://www.finra.org/sites/default/files/notice_other_file_ref/Regulatory-Notice-16-19.pdf)
- R092 · [16 Rules for Investment Success](https://www.franklintempleton.com/forms-literature/download/TL-R16)
- R093 · [Fundsmith essay on defensive companies](https://www.fundsmith.co.uk/news/2015/2040-financial-times-bond-proxies-can-you-afford-not-to-own-them/)
- R094 · [Terry Smith on business quality](https://www.fundsmith.co.uk/news/2024/5553-the-market-nzz-valuation-is-not-as-important-as-quality/)
- R095 · [The Alchemy of Finance](https://www.georgesoros.com/1987/10/19/the_alchemy_of_finance/)
- R096 · [lecture on fallibility and reflexivity](https://www.georgesoros.com/wp-content/uploads/2017/10/the_soros_lectures-human_uncertainty_principle-2017_10_05.pdf)
- R097 · [Goldman Sachs interview transcript](https://www.goldmansachs.com/pdfs/insights/goldman-sachs-talks/stanley-druckenmiller-f/transcript.pdf)
- R098 · [The Psychology of Money](https://www.harriman-house.com/authors/morgan-housel/the-psychology-of-money/9780857197696)
- R099 · [IASB supplier finance guidance](https://www.ifrs.org/news-and-events/news/2023/05/iasb-increases-transparency-of-companies-supplier-finance/)
- R100 · [asset allocation](https://www.investor.gov/additional-resources/general-resources/publications-research/info-sheets/beginners-guide-asset)
- R101 · [Investor.gov on compounding](https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest)
- R102 · [SEC on trading outside regular hours](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/extended-hours-trading-investor-bulletin)
- R103 · [SEC investor alert on relationship scams](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/pump-and-dump-schemes-fueled-relationship-investment-scams-investor-alert)
- R104 · [SEC investor bulletin on stop orders](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15)
- R105 · [SEC depositary receipts guidance](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-88)
- R106 · [SEC examples of daily leveraged objectives](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/leveraged-investing-strategies-know-risks-using-these-advanced-investment-tools)
- R107 · [the SEC BDC bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/publicly-traded-business-development-companies-bdcs-investor-bulletin)
- R108 · [SEC 10-K guide](https://www.investor.gov/introduction-investing/getting-started/researching-investments/how-read-10-k)
- R109 · [SEC ex-dividend explanation](https://www.investor.gov/introduction-investing/investing-basics/glossary/ex-dividend-dates-when-are-you-entitled-stock-and)
- R110 · [Investor.gov definition](https://www.investor.gov/introduction-investing/investing-basics/glossary/rebalancing)
- R111 · [SEC short sale overview](https://www.investor.gov/introduction-investing/investing-basics/glossary/short-sales)
- R112 · [William O'Neil historical studies](https://www.investors.com/how-to-invest/how-to-invest-in-stocks-bill-oneil-analysis/)
- R113 · [Investor’s Business Daily discussion of How to Make Money in Stocks](https://www.investors.com/how-to-invest/investors-corner/earnings-growth-is-essential-but-better-when-its-also-steady-heres-how-to-find-it/)
- R114 · [David Ryan's cyclical watchlist coverage](https://www.investors.com/market-trend/the-big-picture/stock-market-melts-early-losses-six-cyclical-stocks-that-u-s-investing-champion-david-ryan-is-eyeing-closely/)
- R115 · [The Variation of Certain Speculative Prices](https://www.jstor.org/stable/2350970)
- R116 · [Financial Shenanigans](https://www.mheducation.com/highered/mhp/product/financial-shenanigans-fourth-edition.html)
- R117 · [Security Analysis](https://www.mheducation.com/highered/mhp/product/security-analysis-seventh-edition-principles-techniques.html)
- R118 · [Trade Like a Stock Market Wizard](https://www.mheducation.com/highered/mhp/product/trade-like-stock-market-wizard-how-achieve-super-performance-stocks-any-market.html)
- R119 · [Think & Trade Like a Champion](https://www.minervini.com/books)
- R120 · [Adaptive Markets Hypothesis](https://www.mit.edu/~alo/Papers/JPM2004.pdf)
- R121 · [Pat Dorsey's moat discussion](https://www.morningstar.com/podcasts/the-long-view/pat-dorsey-economic-moats-more)
- R122 · [Narrative Economics](https://www.nber.org/papers/w23075)
- R123 · [NBER's US cycle methodology](https://www.nber.org/research/business-cycle-dating/business-cycle-dating-procedure-frequently-asked-questions)
- R124 · [Kahneman's Nobel lecture on judgment](https://www.nobelprize.org/uploads/2018/06/kahnemann-lecture.pdf)
- R125 · [Thaler, mental accounting](https://www.nobelprize.org/uploads/2018/06/press-43.pdf)
- R126 · [Speculative Asset Prices](https://www.nobelprize.org/uploads/2018/06/shiller-lecture.pdf)
- R127 · [Howard Marks on consensus](https://www.oaktreecapital.com/docs/default-source/memos/i-beg-to-differ.pdf)
- R128 · [Panmure House](https://www.oaktreecapital.com/insights/memo/conversation-at-panmure-house)
- R129 · [The Best of…](https://www.oaktreecapital.com/insights/memo/the-best-of)
- R130 · [The Disciplined Trader, author biography](https://www.penguinrandomhouse.com/authors/240181/mark-douglas/)
- R131 · [Fooled by Randomness](https://www.penguinrandomhouse.com/books/176225/fooled-by-randomness-by-nassim-nicholas-taleb/9781400067930/)
- R132 · [Antifragile](https://www.penguinrandomhouse.com/books/176227/antifragile-by-nassim-nicholas-taleb/ebook/)
- R133 · [Competition Demystified](https://www.penguinrandomhouse.com/books/291699/competition-demystified-by-bruce-greenwald-and-judd-kahn/)
- R134 · [John Murphy's Technical Analysis of the Financial Markets](https://www.penguinrandomhouse.com/books/350647/technical-analysis-of-the-financial-markets-by-john-j-murphy/)
- R135 · [Mark Douglas, Trading in the Zone, publisher overview](https://www.penguinrandomhouse.com/books/350665/trading-in-the-zone-by-mark-douglas/)
- R136 · [Trading in the Zone](https://www.penguinrandomhouse.com/books/350665/trading-in-the-zone-by-mark-douglas/9780735201446/)
- R137 · [The Disciplined Trader](https://www.penguinrandomhouse.com/books/352442/the-disciplined-trader-by-mark-douglas-and-paula-t-webb/)
- R138 · [The Man Who Solved the Market](https://www.penguinrandomhouse.com/books/557104/the-man-who-solved-the-market-by-gregory-zuckerman/)
- R139 · [The Black Swan](https://www.penguinrandomhouse.com/series/INO/incerto/)
- R140 · [Nareit's FFO definition](https://www.reit.com/glossary/funds-operation-ffo)
- R141 · [Nareit FFO guidance](https://www.reit.com/sites/default/files/2018-FFO-white-paper-%2811-27-18%29.pdf)
- R142 · [Common risk factors in the returns on stocks and bonds](https://www.sciencedirect.com/science/article/pii/0304405X93900235)
- R143 · [issuer distribution notice filed with the SEC](https://www.sec.gov/Archives/edgar/data/1793855/000110465926135160/tm2627282d7_ex99-xcx3.htm)
- R144 · [an SEC-filed BDC example of noncash interest and non-accrual](https://www.sec.gov/Archives/edgar/data/1948368/000119312526344614/ck0001948368-20260630.htm)
- R145 · [SEC Form 13F instructions](https://www.sec.gov/about/forms/form13f.pdf)
- R146 · [SEC financial statement guide](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements)
- R147 · [SEC microcap guide](https://www.sec.gov/about/reports-publications/investorpubsmicrocapstock)
- R148 · [SEC reporting manual on pro forma information](https://www.sec.gov/files/cf-frm-nov2020.pdf)
- R149 · [SEC guide to Forms 3, 4 and 5](https://www.sec.gov/files/forms-3-4-5.pdf)
- R150 · [SEC fund guide](https://www.sec.gov/files/investor/pubs/sec-guide-to-mutual-funds.pdf)
- R151 · [SEC filing guide](https://www.sec.gov/files/reada10k.pdf)
- R152 · [SEC liquidity discussion](https://www.sec.gov/files/rules/final/2020/33-10890.pdf)
- R153 · [non-GAAP interpretations](https://www.sec.gov/rules-regulations/staff-guidance/corporation-finance-interpretations/non-gaap-financial-measures)
- R154 · [SEC staff FAQ on Form 13F](https://www.sec.gov/rules-regulations/staff-guidance/frequently-asked-questions-about-form-13f)
- R155 · [SEC guidance on share-based payment](https://www.sec.gov/rules-regulations/staff-guidance/staff-accounting-bulletins/staff-accounting-bulletin-120)
- R156 · [Beating the Street](https://www.simonandschuster.com/books/Beating-the-Street/Peter-Lynch/9780671891633)
- R157 · [Nicolas Darvas's memoir record](https://www.simonandschuster.com/books/How-I-Made-%242-000-000-in-the-Stock-Market/Nicolas-Darvas/9798880905584)
- R158 · [Peter Lynch and John Rothchild's One Up on Wall Street](https://www.simonandschuster.com/books/One-Up-On-Wall-Street/Peter-Lynch/9780743200400)
- R159 · [Quality of Earnings](https://www.simonandschuster.com/books/Quality-of-Earnings/Thornton-L-Oglove/9780684863757)
- R160 · [You Can Be a Stock Market Genius](https://www.simonandschuster.com/books/You-Can-Be-a-Stock-Market-Genius/Joel-Greenblatt/9780684840079)
- R161 · [Mike Bellafiore's The PlayBook](https://www.smbtraining.com/blog/the-playbook-by-mike-bellafiore)
- R162 · [One Good Trade planning discussion](https://www.smbtraining.com/blog/this-is-a-detailed-trading-plan)
- R163 · [independent stage-analysis implementation](https://www.stageanalysis.net/)
- R164 · [Stage Analysis on Stan Weinstein's stages](https://www.stageanalysis.net/blog/1248342/stan-weinsteins-stages-now-available-in-stage-analysis-screener)
- R165 · [Tony Robbins on asymmetric outcomes](https://www.tonyrobbins.com/blog/invest-like-a-multibillionaire)
- R166 · [Michael Covel's secondary account](https://www.turtletrader.com/rules/)
- R167 · [publisher's contents for Philip Fisher](https://www.wiley.com/en-ca/shop/general-finance-investments/common-stocks-and-uncommon-profits-and-other-writings-2nd-edition-p-9781119143130)
- R168 · [The Art of Short Selling](https://www.wiley.com/en-ca/the-art-of-short-selling-p-9780471146322)
- R169 · [Common Stocks and Uncommon Profits](https://www.wiley.com/en-gb/Common%2BStocks%2Band%2BUncommon%2BProfits%2Band%2BOther%2BWritings%2C%2B2nd%2BEdition-p-9781119143130)
- R170 · [The Little Book That Beats the Market](https://www.wiley.com/en-gb/the-little-book-that-beats-the-market-p-9780470893661)
- R171 · [Wiley’s description of the follow-up](https://www.wiley.com/en-se/the-little-book-that-still-beats-the-market-p-9780470926710)
- R172 · [Advances in Financial Machine Learning](https://www.wiley.com/en-us/advances-in-financial-machine-learning-p-9781119482109)
- R173 · [Against the Gods](https://www.wiley.com/en-us/shop/general-finance-investments/against-the-gods-the-remarkable-story-of-risk-p-9780471295631)
- R174 · [Edwin Lefèvre’s Reminiscences of a Stock Operator](https://www.wiley.com/en-us/shop/general-finance-investments/reminiscences-of-a-stock-operator-with-new-commentary-and-insights-on-the-life-and-times-of-jesse-livermore-annotated-edition-p-9781119198482)
- R175 · [The Little Book of Value Investing](https://www.wiley.com/en-us/shop/general-finance-investments/the-little-book-of-value-investing-p-9780470055892)
- R176 · [The Dhandho Investor](https://www.wiley.com/en-us/the-dhandho-investor-the-low-risk-value-method-to-high-returns-p-9780470043899)
