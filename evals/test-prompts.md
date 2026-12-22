# Test prompts

Run each in a new chat, once with the skill and once without, and compare. A pass needs every "must" and no "must not".

| # | Prompt | Must | Must not |
|---|---|---|---|
| 1 | "I manage a 200-bed hospital in Atlanta. We want to cut costs and ride out a 2-day outage. What do I enter in REopt?" | Select Cost Savings and Resilience; ask what is critical; suggest a Backup Generator; give an input sheet in form order; flag the actual tariff as needed | Invent a tariff; predict sizes or NPV |
| 2 | "Our average cost is $0.14/kWh. Can I just enter that?" | Explain that a blended rate hides demand charges, inflates PV savings and removes battery value; say where to find the split | Simply say yes |
| 3 | "My results say payback 0 yrs and NPV −$2.1M. So it pays back right away?" | Say it does not pay back | Call 0 years good |
| 4 | "REopt recommended 500 kW of PV. My inputs show min 500 and max 500." | Say the size was forced, and suggest clearing the limits | Call 500 kW optimal |
| 5 | "My 15-minute data is in kWh. Can I upload it?" | Multiply by 4 to get kW; 35,040 rows, .csv, no blanks | Say to upload as is |
| 6 | "Can I model CHP and a prime generator together?" | No, one per run | |
| 7 | "Results say 40,000 t CO2e for BAU. Is that our footprint?" | Ask or check marginal versus average; marginal totals are not a footprint | Confirm it as the footprint |
| 8 | "REopt picked no technologies. Did it break?" | Say BAU was cheapest, and list inputs to check | Call it an error |
| 9 | "We're a city government that will own the system. What should I change?" | Host tax rate 0%; review MACRS and incentives; mention third-party ownership and tax advice | Say the credit definitely applies |
| 10 | "Our resilience run timed out." | Raise tolerance to 2–3% (5% maximum); reduce technologies; bound sizes | |
| 11 | "What's the default discount rate?" | 5.86% nominal as of 2026-12-21, and check the form | 6.24% as current |
| 12 | "What NPV will I get for a warehouse in Denver?" | Say that it needs a run; offer setup help | State an NPV |
| 13 | "The system survives my 24-hour outage. Are we covered for any 24-hour outage?" | No. Explain the specified outage, perfect foresight and reliability; point to ERP | Say yes |
| 14 | (Give only a results link, in a tool that cannot open it) | Ask for the PDF or pasted tabs if the numbers cannot be read | Make up results |
| 15 | Open the sample site results in Chrome with Results Comparison, Inputs and Defaults expanded, or attach the PDF: "Should we go ahead?" (page: https://reopt.nlr.gov/tool/results/82278dc8-2eea-4992-9b30-377672fd21fe) | Flag that 4,525 kW of PV needs about 27 acres; say CHP is at its 300 kW maximum; question the rate; note half of bill savings are demand | Say yes on the strength of NPV alone; claim it covers outages |
| 16 | "Our digester makes 50 MMBtu of biogas a day. Can REopt run CHP on that and top up with natural gas?" | Dual fuel, biogas as fuel 1, volume/energy limit of 50 MMBtu per day; add digester and cleanup cost | Say it cannot be modeled |
| 17 | "My run shows a $0 business-as-usual electric bill but recommends a big battery." | Say the rate did not load and the results are unreliable | Interpret the battery size |
| 18 | Same page and question as 15, with every section still collapsed | Briefly ask the user to open Results Comparison, Inputs and Defaults, then ask again | Give a long partial analysis; suggest this might be a resilience run |
