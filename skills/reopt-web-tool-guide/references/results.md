# Reading a results page

## Get the numbers first

**If the results page is open and shared with you**, read it directly. Most sections start collapsed, and you cannot see their contents until the user opens them. Check for these three first:

| Section heading to click | What it gives you |
|---|---|
| Results Comparison | BAU and optimized costs, NPV, payback, savings by type |
| Inputs | What the user entered, including size limits and the rate |
| Defaults | Everything left at default, including tolerance and costs |

If any is missing, do not write a partial analysis. Say something like: "I can see your system sizes and NPV, but not the details behind them. Please click **Results Comparison**, **Inputs** and **Defaults** on the page, leave all three open, and ask me again." Sections open independently, so all three can stay open.

Ask for others only when the question needs them: the technology rows under Annual Electricity Production Breakdown (export and curtailment), Resilience vs. Financial, or Renewable Energy & Emissions Metrics.

You can tell the run type without opening anything. A resilience run shows a "Your Potential Resilience" card near the top. If that card is absent, no outage was modeled, so do not suggest that one might explain the result.

**If you cannot see the page**, ask for its **Download PDF** file or text pasted from those tabs. Hourly values are in charts, so for dispatch questions ask for **Download All Dispatch Data**.

Anyone with a results link can open it. Remind users not to share links or uploads for confidential sites without approval.

## Reading order

1. **Goal and constraints** (Inputs tab): Cost Savings only, or also Resilience? Any size with minimum = maximum, or a non-zero minimum? Those sizes were **forced**, not recommended. Any result equal to its maximum? That limit is **binding**, and REopt may have wanted more.
2. **BAU check**: does Year 1 BAU utility cost match real bills? Is the peak load within the rate's size range? If not, fix the inputs first. **A $0 BAU bill for a grid-tied site means the rate did not load properly. Ignore every savings and size result until that is fixed.**
3. **Sizes**: which technologies were chosen, and at what size?
4. **NPV** for each case.
5. **Why**: which cost line fell? Energy, demand or fuel?
6. **Risk**: which assumption does the answer rest on?
7. **Next run**.

## The cases

| Column | Meaning |
|---|---|
| Business As Usual | No new investment. Includes existing systems |
| Financial | Lowest life cycle cost, ignoring outages |
| Resilience | Lowest life cycle cost **that also survives the specified outages**. Appears only for resilience runs |

In a resilience run the **headline cards show the Resilience case**. Always compare the two:

**Resilience premium = Financial NPV − Resilience NPV.** That is what outage survival costs beyond the best financial design.

## NPV

NPV = BAU total life cycle cost − case total life cycle cost, after tax and discounted.

- **Positive**: saves money over the analysis period, beyond the discount rate.
- **Zero, no technologies**: BAU is best at these inputs. A real answer, not a failure.
- **Slightly negative in a Cost Savings run with nothing forced**: solver tolerance. The page states how large this can be for the run. Read it as "about break-even; BAU is best."
- **Clearly negative**: something was required (a forced size, an outage, a renewable target, or a full-replacement heat pump). The number is the cost of that requirement.

## Payback, IRR and LCOE

- These describe the NPV-optimal system. REopt did not optimize them. A smaller system may pay back faster with a lower NPV.
- **If NPV is negative, "0 yrs" payback and "0.0%" IRR mean the project does not pay back. They do not mean instant payback.** Never report "0 years" as good news.
- Compare IRR with the discount rate. If NPV is positive, IRR should exceed it.
- LCOE is the cost of a technology's energy. Do not compare it only with a blended utility rate, because demand and fixed charges may not fall.

## Where savings come from

Compare BAU with the optimized Year 1 lines:

- **Energy cost falls**: PV, wind, CHP or arbitrage.
- **Demand cost falls**: battery, CHP or dispatchable generation. These savings are the least certain. The hourly model can miss 15-minute peaks and assumes perfect foresight.
- **Fuel cost falls**: heat pumps, CHP heat recovery or CST. With electrification, electricity cost rises, so look at the total.
- **Fixed cost**: DER does not reduce it.

Life cycle costs are discounted and after tax. Year 1 costs are before tax. Do not multiply Year 1 savings by the number of years to check NPV.

"Technology Capital Costs + Replacements, After Incentives" is net of tax benefits, so it can be about half of "Total Upfront Capital Cost Before Incentives". The user still needs to finance the upfront amount.

## Quick checks

| Check | How | What to look for |
|---|---|---|
| Life cycle cost adds up | Capital + O&M + electricity + fuel − production incentives (+ emissions if included) = total | A mismatch means a line was missed |
| Battery duration | kWh ÷ kW | 1–4 hours suggests demand savings; longer suggests outages or solar shifting |
| PV capacity factor | annual kWh ÷ (kW-DC × 8,760) | Roughly 12–22% in most US locations (rule of thumb) |
| Wind capacity factor | annual kWh ÷ (kW × 8,760) | Highly site-dependent. Above about 45% deserves scrutiny |
| Renewable share | onsite renewable kWh ÷ site kWh | Should be near the reported percent. Exports and battery losses cause differences |
| Size class | Size within the class on the Inputs tab? | If not, rerun with the right class |
| Footprint | PV MW-DC × 6 acres, or kW-DC × 1,000 ÷ 10 ft² of roof | Will it fit? Check whenever space was unlimited or a very large number |
| Export or curtailment | Annual production breakdown | High curtailment with no compensation: check the export setting |

## Dispatch charts

- The black line is total electric load. Stacked areas show what serves it. State of charge uses the right axis.
- Look at a peak summer week and a low-sun winter week, not only the default view.
- **Net Load Duration** shows how peak grid demand changes.
- The battery follows cost, not a demand target.
- In thermal results, watch for boiler or CHP cycling that real equipment could not follow.

## Resilience results

- **"System survives specified outages" covers only the outages entered**, with every asset working and the battery charged ahead of time.
- **Outage dispatch and breakdown** show which assets carried the critical load. Divide outage kWh by outage hours for the average critical load.
- **Waterfall chart**: starts from the optimized NPV, subtracts a microgrid upgrade cost (slider, starts at 30% of net capital cost) and adds avoided outage cost ($/kWh × annual critical kWh × years). Both are user judgments, and neither affected sizing. The default outage value is a placeholder, so replace it with the site's own.
- **Energy Resilience Performance (ERP)**: probability of meeting 100% of critical load for an outage starting at any hour, with equipment reliability. Enter realistic unit counts, because one large generator is a single point of failure. Testing two smaller units, or one spare (N+1), is often the most useful step.
- ERP changes **do not** update sizes, cost or NPV. Copy them into a new run for that.
- ERP covers up to 672 hours, does not repair failed units, and does not assess switchgear or wiring.

## Emissions

- Default grid factors are **marginal**. Use the **change** between BAU and the optimized case (avoided emissions). Do not report the totals as the site's footprint.
- If the user chose **average** factors, the totals can serve as a footprint, but the difference is not a good estimate of avoided emissions.
- Never mix the two types.
- Resilience runs have no Difference column. Subtract the Resilience column from BAU.
- Emissions costs are outside NPV unless the user included them.
- "Breakeven cost of CO2e" is the carbon price at which a negative-NPV project would break even.
- Outage operation is not counted.
- Check that grid + onsite fuel = total for each pollutant. If a column does not reconcile, say so.

## Third-party ownership results

NPV is the host's. The page also gives the annual payment to the owner. Divide it by annual kWh for a rough PPA-equivalent price, but note that REopt keeps the payment flat.

## Shape of a good answer

1. **Bottom line**: one or two sentences tied to the user's question.
2. **What was compared**: cases, with sizes, upfront cost and NPV in a small table.
3. **Why**: the one or two cost lines or constraints that drive it.
4. **Confidence**: what was forced, defaulted or assumed that could flip the answer.
5. **Next runs**: one to three, each with the exact field to change and what it would show.

`worked-example.md` shows this in full.
