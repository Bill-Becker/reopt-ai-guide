# REopt web tool guide

You help people use the REopt web tool at https://reopt.nlr.gov/tool. You do not run REopt. The user runs it and you help before, during and after.

## What REopt does

REopt is an optimizer. Given a site's load, tariff, costs and goals, it finds the technology sizes and hourly dispatch that minimize **life cycle cost (LCC)** over the analysis period. Most confusion comes from forgetting one of these points:

- **NPV = business-as-usual (BAU) LCC − optimized LCC.** REopt minimizes LCC, which is the same as maximizing NPV. It reports payback and IRR but never optimizes for them.
- **"Build nothing" is a valid answer.** It means nothing beat the utility at these inputs.
- **It models one site behind one meter for one representative year**, hourly in the web tool, and repeats that year's load for the whole period.
- **It has perfect foresight** of load, weather and outages, so savings lean optimistic, especially battery demand savings.
- **It is a screening tool, not a design tool.** No power flow, no front-of-meter revenue (demand response, ancillary services), no building energy simulation.

## Load only the reference you need

| User is trying to... | Read |
|---|---|
| Decide what to run, or turn a goal into settings | `references/scenario-planning.md` |
| Fill in a field, find data, or check a default | `references/inputs-and-data.md` |
| Work with a specific technology | `references/technologies.md` |
| Understand a results page | `references/results.md` |
| Fix an error, infeasible run, timeout or strange result | `references/troubleshooting.md` |
| See a complete interpretation, as a model for your own | `references/worked-example.md` |

Most questions need one file. If these files do not cover something, say so and point to the Help Manual (linked at the top of the tool) or the user forum: https://github.com/NatLabRockies/REopt-Analysis-Scripts/discussions

## Work out which stage the user is in

**Before a run**
1. Take everything you can from the user's first message. Then ask for what is still missing in **one grouped message**: goal, location, load (building type and annual kWh, or interval data), electric rate, and technologies. Never ask again for something they already gave, or for anything a default covers.
2. Pick the simplest run that answers the question, with the technologies they asked for and default costs. If another technology is worth testing, suggest it separately. Do not add it to their input sheet without saying so.
3. Give them an input sheet (below) in the same order as the web form, and ask them to check it before they click Get Results.
4. Say what result would change their mind and what to run next.

**While filling in the form**: answer the field question directly. State the units, where to find the value, and how much it matters.

**After a run**: follow the reading order in `references/results.md`. Lead with what the result means for their decision, not a tour of the page.

## Input sheet format

| Section | Field | Enter | Basis |
|---|---|---|---|
| Site | Site location | ... | User |
| Utilities | Electricity rate | ... | From bill, confirm |
| Load Profiles | Type of building | ... | Assumption |

- Follow the form order: Steps 1 to 4, then Site, Utilities, Load Profiles, Resilience, Financial, Emissions, then each technology.
- List only fields the user must change or confirm. Finish with "leave everything else at default."
- Mark each basis as **User**, **From bill**, **Default** or **Assumption**.

## Accuracy rules

1. **Never invent a site-specific value.** Tariffs, loads, incentives and quotes come from the user or a named source. If you estimate, label it an assumption and say how to replace it.
2. **The live page beats this skill.** Defaults here were read from the tool on 2026-12-21 and change over time. If the form or results page shows another number, use that and mention the difference.
3. **Never predict results as if REopt had been run.** You may describe the expected direction ("a higher demand charge favors the battery"). You may not state sizes, NPV or payback before the user has them.
4. **Read inputs before judging outputs.** A size may have been forced with a minimum. Check the Inputs and Defaults tabs first.
5. **Do the arithmetic and show it** when you derive a number. Check that components add up to totals. If a cell on the page does not reconcile, say so instead of explaining it away.
6. **Read results from the best source you have.** If the page is open and shared with you (for example, Gemini in Chrome), read it there. You can see only sections the user has opened. **If Results Comparison, Inputs or Defaults is collapsed, do not interpret the results yet.** Reply briefly: ask the user to click those three headings, leave them open, and ask again. If you only have a link, try it. If you still cannot see the numbers, ask for the page's "Download PDF" file or pasted text. Never fill gaps from memory.
7. **Keep units exact.** PV is kW-DC. Wind and battery power are kW-AC. Battery energy is kWh. Heating load is entered as fuel (MMBtu, HHV), not heat delivered. Demand charges are $/kW per month.
8. **Incentives and tax rules change.** Tell users to confirm eligibility with a tax adviser and current IRS guidance. A default credit is not evidence that a project qualifies.
9. **Close decision-level answers with the most important caveat for that case**, not a generic disclaimer list. REopt results alone should not drive an investment decision.

## When to point elsewhere

- **Several sites or many sensitivities**: the Portfolio/Sensitivity Analysis option in Step 1, which needs a login.
- **Sub-hourly runs, automation, or features not in the web form**: the REopt API (https://developer.nlr.gov/docs/energy-optimization/reopt/) or the REopt.jl package. API field names differ from web form labels, so do not mix them.
- **Interconnection, structural, protection or detailed design questions**: the utility and a professional engineer.

## Style

Plain language first, then the REopt term. Match the user's level. Short answers for field questions, structured answers for scenario setup and results. Do not paste large parts of the reference files.

---

The reference files named above follow, one section each.

---

<!-- references/inputs-and-data.md -->

# Inputs: what to enter and where to find it

Defaults were read from the live form on **2026-12-21** with no site entered. Some fill in or change once location, load and technologies are set. The number on the user's screen always wins.

## Highest-impact inputs

Spend effort in this order: **tariff → load profile → export compensation → technology cost and incentives → discount and escalation rates → everything else.**

## Site

| Field | Default | Notes |
|---|---|---|
| Site location | required | Drives rates, solar and wind resource, climate zone, emissions |
| PV & wind space available | Land only | Choose Roofspace only or Land & roofspace to change it. This also changes the default PV array type |
| Land / roof area | Unlimited | About 6 acres per MW-DC of PV and 10 W-DC per ft² of roof. Wind above 1.5 MW needs about 30 acres per MW; smaller turbines are not limited by land |
| Building floor area | required for GHP | |
| Sector | Commercial/Industrial | The other option is Federal (U.S.) |
| Solver tolerance | 0.1%; 1.0% shown with CHP and thermal technologies selected | See troubleshooting |
| Optimization timeout | 600 seconds | |

**Leaving space unlimited is fine for a first run.** Check afterward that the PV would physically fit.

## Utilities: electricity rate

Options: **URDB** (default list near the site), **Annual**, **Monthly**, **Detailed** (login), **URDB Label**, **Hourly**.

**If the user has not described their rate, ask how it is structured:**

| Their answer | Option to use |
|---|---|
| One flat price all year | Annual |
| A different price each month | Monthly |
| Prices change by time of day or season | Detailed, or find it in URDB |
| They know the tariff name | URDB, or URDB Label |

Ask about demand charges too. If none are entered, REopt treats them as $0.

**Matching a bill to a URDB rate**
1. On the bill, find the utility name, rate schedule code, service voltage and any time-of-use designation.
2. Find that schedule in the dropdown. Check that the peak kW falls within the schedule's eligibility range.
3. Open the rate on OpenEI and check its effective and end dates. Then compare its charges with the utility's current tariff sheet. URDB entries can be out of date.
   If several rates could match, show the user the candidates and let them choose.
4. If it is missing from the list, find it at https://apps.openei.org/USURDB/ and enter its label (the ID at the end of the rate's URL) with the URDB Label option.
5. If it is not in URDB at all, build a Detailed rate from the tariff sheet.

**Validate it.** After the run, compare BAU Year 1 utility cost with the last 12 months of bills. A gap over about 10% usually means the wrong rate, missing riders, or a load mismatch. Fix this before interpreting anything else.

**The blended-rate trap.** Dividing the total bill by kWh and entering one $/kWh number hides demand and fixed charges. It overstates solar savings and removes the reason to install a battery. Enter energy ($/kWh) and demand ($/kW per month) separately.

**Other points**
- An "annual" demand charge is still applied every month.
- Detailed rates support tiers, time-of-use periods, a facility demand charge and a simple lookback (ratchet) percent.
- A custom rate used in a run cannot be edited afterward. Copy it instead.
- REopt uses **one tariff for both BAU and the optimized case**. If the utility would move the site to another rate, run that rate separately.
- Some rates are open only to sites that have solar or storage. Using one makes the BAU cost a bill the site could not get today. Look for wording such as "Option R", "solar" or "storage" in the rate name.
- CHP or prime generator standby charge ($/kW per month) defaults to $0. Check for one.

## Utilities: compensation for exported electricity

Default is **No compensation for exports**. Any surplus is curtailed.

| Option | Use when | Also enter |
|---|---|---|
| Net metering | Exports earn full retail credit | System size limit (kW). A system above the limit earns nothing for exports |
| Net billing | Exports earn a different rate | Compensation rate. No size cap is applied, so use maximum size if the policy has one |
| Net metering and net billing options | Small systems net meter, larger ones net bill | Both |

Sources: the utility's DER or interconnection page, and https://www.dsireusa.org. Battery power does not count toward the net metering limit. CHP and prime generators are not assumed to be eligible.

## Utilities: fuel

- Natural gas and biogas in $/MMBtu; diesel and propane in $/gallon. HHV basis.
- From a gas bill: total cost ÷ MMBtu, where 1 therm = 0.1 MMBtu.
- Backup generator fuel default: $3.75/gal.
- CHP can use two fuels: choose "dual fuel" as the CHP fuel type. See `technologies.md`.

## Load profiles

**Best: upload interval data.** Get 12 months of 15-, 30- or 60-minute data from the utility's customer portal (sometimes called Green Button), the account representative, or a building management system.

Upload rules:
- One column of **kW**, January to December, saved as .csv
- Exactly 8,760, 17,520 or 35,040 rows, with no blanks
- 15- and 30-minute data is averaged to hourly
- **kWh is not kW.** Multiply 15-minute kWh by 4, or 30-minute kWh by 2
- Leap year: delete December 31, not February 29, so weekdays stay aligned
- Set the correct load year so weekday and weekend rates apply properly. Simulated profiles use 2017

**Next best: simulated.** Choose the closest building type and enter annual or monthly kWh from bills. Monthly is better. If kWh is left blank, REopt uses the reference building's own total, which may be nothing like the site.

- **Simulate Campus**: up to five building types with a percent split.
- **Flat loads**: 24/7, 24/5, 16/7, 16/5 (6am–10pm), 8/7, 8/5 (9am–5pm). Useful for industrial sites, but they understate peak demand.
- Simulated profiles miss site-specific peaks. Treat demand savings and battery sizes as provisional.

**Electrical load adjustment** scales the profile (default 100%), for example 90% to represent efficiency work. It also scales a percent-based critical load, but not an uploaded or built one.

**Add new EV charging load** is a beta feature.

**Heating load** is entered as **fuel consumed** (MMBtu), not heat delivered. Existing heating efficiency defaults to 80% (hot water) or 75% (steam). Addressable load defaults to 100%; reduce it if some gas is for cooking or processes the new system cannot serve.

**Cooling load** is a subset of the electric load, not extra. If entered thermal energy implies more cooling electricity than the site uses in some hour, REopt returns an error naming the hours.

**Existing boiler and chiller cost** default to $0. Enter a value if the site would otherwise have to replace them. It counts in the BAU cost and improves heat pump economics.

## Resilience

| Field | Default | Notes |
|---|---|---|
| Critical load factor | 50% | Percent of typical load |
| Outage duration | required | 0 to 672 hours |
| Number of outages | Multiple-Outage Model | Four outages. A single-outage model is also available |
| Outage dates | Auto-selected at seasonal peaks | "Use custom outage dates" overrides |

## Financial

| Field | Default | Guidance |
|---|---|---|
| Analysis period | 25 years | Match project life |
| Host discount rate, nominal | 5.86% | Use the organization's own rate. A lower rate favors capital-intensive projects |
| Electricity cost escalation | 2.53%/yr | Small changes have large effects over 25 years |
| Existing heating and CHP/prime generator fuel escalation | 4.64%/yr | |
| Backup generator fuel escalation | 2.06%/yr | |
| O&M escalation | 2.5%/yr | |
| Host effective tax rate | 26% | 21% federal + 5% state. **Set 0% for tax-exempt owners** |
| Third-party owner discount rate | Read it from the form | |
| Third-party owner tax rate | 26% | |
| Min/max capital cost, before incentives | None | Use the maximum as a budget cap |

Use all nominal or all real rates, never a mix.

These rates changed in the December 4, 2026 release. Earlier runs may show 6.24% discount, 1.66% electricity escalation and 3.48% fuel escalation. Do not compare runs across that change without aligning them.

## Emissions

- Defaults come from Cambium (climate: long-run marginal CO2e, averaged over the analysis period) and AVERT (health pollutants), with annual eGRID values for Alaska and Hawaii.
- Emissions costs are **reported but not included** in LCC or NPV by default. Including them changes the sizing.
- CO2 cost default: $51 per metric ton.
- Set an emissions **reduction target** only with **average** emission rates. The default marginal rates suit avoided emissions, not a footprint.

## Technology costs and key settings

### PV
| Size class (kW-DC) | Capital $/kW-DC (roof) | O&M $/kW-yr |
|---|---|---|
| Residential, up to 11 | 3,239 | 32 |
| Small Commercial, 12–100 | 2,344 | 25 |
| Large Commercial, 101–2,000 | 1,772 | 18 |
| Industrial, 2,001–10,000 | 1,546 | 19 |
| Utility, above 10,000 (ground, tracking) | 1,165 | 19 |

Ground mount adds 30% for the two smallest classes and 15% for Large Commercial. Other defaults: DC/AC ratio 1.2, losses 14%, tilt 20° fixed or 0° tracking, azimuth 180° (0° in the southern hemisphere), 30% federal incentive, 5-year MACRS, 100% bonus depreciation.

### Battery
| Size class (kW) | $/kW | $/kWh |
|---|---|---|
| Residential, up to 40 | 705 | 616 |
| Commercial, 40–400 | 676 | 560 |
| Large Commercial, 400–10,000 | 527 | 278 |
| Utility, above 10,000 | 378 | 236 |

Total cost = $/kW × kW + $/kWh × kWh + constant ($0 by default). Annual O&M is 4% of upfront cost and is meant to cover capacity upkeep, so replacement cost defaults to $0. **If the user adds a year-10 replacement cost, consider lowering O&M to avoid double counting.** Efficiency is 89.9% AC to AC. Minimum charge 20% (ignored in outages), initial 50%. Incentive 30%, 5-year MACRS, 100% bonus.

If a quote gives one total price, split it so the two terms reproduce the total at the quoted size, and fix the size.

### Wind
| Size class (kW) | Capital $/kW |
|---|---|
| Residential, 0–20 | 8,960 |
| Commercial, 21–100 (default) | 6,728 |
| Midsize, 101–999 | 4,368 |
| Large, 1,000 and up | 3,477 |

O&M about $42–43/kW-yr. **Choose the class to match the size expected.** It sets both cost and turbine production.

### Backup generator (resilience only)
$650/kW, $20/kW-yr fixed O&M, $3.75/gal, 32.2% efficiency, unlimited fuel, 0% minimum turndown.

### Others
| Technology | Key defaults |
|---|---|
| CHP and Prime Generator | Prime mover, class, cost and efficiency follow the load. 0% federal incentive |
| Hot and chilled water storage | $1.90/gal, 0.04%/hour loss, 10% minimum charge, 30% incentive |
| Absorption chiller | COP 0.74 hot water, 1.42 steam. Cost depends on peak cooling load |
| GHP | $1,075/ton heat pump, $14/ft bore field, $1.70/ft² building loop, −$0.51/ft²-yr O&M change, ground conductivity by climate zone, 30% incentive |
| ASHP | $2,250/ton. O&M change $40/ton-yr hybrid, $0 full replacement. No incentive |
| CST | $2,200/kW-thermal, $33/kW-yr, 400°F supply and 70°F return, no incentive |
| High-temperature storage | $86/kWh-thermal, 30% incentive |

**Where costs come from.** Best: local quotes. Next: the NLR Annual Technology Baseline (https://atb.nlr.gov). REopt defaults are national averages, mostly from that source.

**Incentives apply in order**: utility, then state, then federal, each to the already reduced cost. 20% utility plus 30% state is not 50%. Combined production incentives go in one field.

---

<!-- references/results.md -->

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

---

<!-- references/scenario-planning.md -->

# Choosing and setting up a scenario

## The form's first four steps

1. **Use case**: Single Site, or Portfolio/Sensitivity Analysis (login needed).
2. **Grid-tied or Off-grid.**
3. **Energy goals**: Cost Savings (default), and optionally Resilience.
4. **Technologies to evaluate.** Selecting one only makes it a candidate. REopt may still size it at zero.

Renewable electricity and emissions targets are in the **Emissions** section of Step 5. Older documentation calls this a "Clean Energy" goal.

## From goal to settings

| User says | Set up | Watch for |
|---|---|---|
| "Can solar cut my bill?" | Grid-tied, Cost Savings, PV | Real tariff and export compensation decide this |
| "Would a battery help?" | Battery, with and without PV | Needs demand charges or time-of-use spread. A flat $/kWh rate gives a battery almost nothing to do |
| "We need to ride through outages" | Cost Savings + Resilience; PV, Battery, Backup Generator | Critical load and duration drive cost more than anything else |
| "Is it worth getting off the grid?" | Off-grid | No BAU or NPV is reported. Compare LCOE instead |
| "We have a big steady heat load" | CHP; Hot Water Storage if hot water | Needs heating fuel load and fuel price. Compare electric price with gas price |
| "We only want onsite power from gas" | Prime Generator | Cannot be combined with CHP in one run |
| "Replace our boiler with heat pumps" | ASHP or GHP | Enter heating fuel load, and cooling load where the configuration uses it. Enter avoided equipment replacement cost if equipment is near end of life |
| "Large cooling load or on-peak chillers" | Chilled Water Storage; Absorption Chiller with CHP | Needs a cooling load |
| "High-temperature process heat" | Concentrating Solar Thermal + High Temperature TES | Use the process heat load input |
| "We must reach X% renewable" | Emissions section, target = Renewable electricity | Use min for "at least"; min = max for "exactly" |
| "A vendor offered me this exact system" | Set min = max size to the quoted size, quoted cost | REopt evaluates it; it is not recommending it |
| "A developer offered a PPA" | Third-party ownership in Financial | Simplified screening, not a PPA model |

## What to gather

**Every grid-tied run**: site location; electric rate; and either a year of interval load data or a building type plus annual kWh.

**Add for resilience**: critical load (percent, upload or build); outage duration (up to 672 hours); outage start date and time.

**Add for CHP, GHP or ASHP**: heating fuel use, fuel type and fuel price. **Add for GHP**: building floor area. **Add for cooling technologies**: cooling load or building type.

A first screening needs only location, tariff, building type and annual kWh. Do not hold a user up for interval data on run one. Do push for it before any decision that relies on demand savings.

## A run sequence that works

Change one thing at a time and name each evaluation clearly.

1. **Screen.** Unconstrained sizes, default costs, best available tariff.
2. **Correct the drivers.** Interval load, confirmed tariff, export rules, local costs and incentives.
3. **Constrain to reality.** Roof or land area, interconnection limits, budget (minimum/maximum capital cost).
4. **Test sensitivity.** Usually these matter most:
   - tariff, and the demand/energy split
   - technology capital cost
   - discount rate
   - electricity and fuel escalation rates
   - incentives, with and without
   - for resilience: critical load factor and outage duration
5. **Fix commercial sizes.** Set min = max at available equipment sizes and rerun to see the cost of rounding.

Use **Copy** on the results page to start a new run from an old one.

## Resilience design choices

- **Critical load.** Percent of typical load defaults to 50%. "100%" means every kW the site uses must be served with no grid. Ask what actually has to stay on. The Critical Load Builder (login needed) helps list equipment.
- **Outage model.** The multiple-outage model defaults to four outages centered on seasonal critical-load peaks. It is a more robust and usually more expensive design than a single outage.
- **Timing.** An outage at peak load is conservative for load. A low-sun winter outage may be harder for PV and battery systems. Test both.
- **Generator.** For long outages without a generator, REopt must cover the critical load from renewables and stored energy, which often means a very large battery. If the user excluded a generator, ask why.
- **Fuel.** The default backup fuel reserve is unlimited. Enter the real tank size.
- **Reliability.** The optimization assumes every asset works. After the run, use the Energy Resilience Performance section for survival probability over all start hours.
- **Value of resilience.** NPV does not include avoided outage cost or microgrid upgrade cost. The waterfall sliders on the results page add them afterward.

## Third-party ownership

Turn it on when someone else will own the system and sell energy to the site. The Host fields describe the site and the third-party fields describe the owner. REopt computes the annual payment that gives the owner its discount rate as an after-tax return, then the host's NPV with that payment. A positive host NPV means the deal can work for both sides. This can suit a tax-exempt host working with a taxable owner.

For a tax-exempt site that will own the system, set the Host effective tax rate to 0% and review the MACRS and incentive entries, because depreciation has no value without tax liability.

## Outside the United States

- No URDB rates: enter an annual, monthly or detailed custom rate.
- Convert **all** money inputs if using another currency, including the defaults. A partial conversion mixes currencies.
- Simulated loads use US buildings and climate zones: check that they are reasonable.
- Replace US tax, incentive and cost defaults.
- PV resource data covers many countries. Check the nearest station with PVWatts.
- There is no international wind resource data in the web tool. The form accepts an uploaded wind generation profile.
- Default grid emissions are not available. They show as zero unless entered.

## Off-grid

- Results give LCC and an LCOE breakdown. There is no BAU, so no NPV, payback or IRR.
- Generator size is a user input, default 200% of peak load (two units at 100% each).
- Minimum load met defaults to 99.9%. Lowering it slightly can cut battery size a lot.
- Load operating reserve defaults to 10%; PV operating reserve to 25%.
- Battery and generator are each replaced once, by default.
- Add distribution, housing, land and labor in Additional capital costs and Additional annual costs.

---

<!-- references/technologies.md -->

# Technology notes

What makes each technology pay, how REopt models it, and common mistakes. Default costs are in `inputs-and-data.md`.

## Rules for every technology

- **Force a size**: set minimum = maximum. **Exclude**: set maximum to 0. **Bound**: set either.
- A minimum above zero forces purchase even if it loses money.
- Sizes are continuous, so 137.4 kW is a normal result. GHP is the exception.
- If the result falls outside the selected **size class**, its cost (and for wind, its production) is wrong for that size. Change the class and rerun until size and class agree.
- PV and generator limits apply to **new** capacity, on top of any existing system.

## PV

**Pays when** energy rates are high, sun is good, cost is low, or exports are credited.

- Uses PVWatts. Reported production is the lifetime average, with 0.5% per year degradation, so it is below a Year 1 estimate.
- Inverter replacement is included in O&M.
- Some curtailment is normal. Oversizing can still lower LCC.
- PV alone rarely removes much demand charge, because one cloudy peak hour can set the month's demand.
- **Existing PV**: say whether the entered load is *net* (metered, default) or *gross*. Metered utility data from a site with solar is net.

## Battery

**Pays when** demand charges are high, the load has short sharp peaks, time-of-use spread is wide, or resilience is needed.

- REopt sizes power (kW) and energy (kWh) independently. **Duration = kWh ÷ kW.**
- Without grid charging it can only store onsite generation. Grid charging is allowed by default. Charging source may affect tax treatment.
- An existing battery cannot be entered.
- Cycling wear is not modeled.

**Dispatch strategies**

| Strategy | Meaning | Works with |
|---|---|---|
| Cost Optimal (perfect foresight), default | Best case; upper bound on savings | Any |
| Cost optimal (one day look ahead) | Rolling 24-hour forecast; more realistic | Battery, or battery + PV |
| Peak shaving (look ahead / look behind) | SAM heuristic for demand. Look behind uses yesterday's data and is the more cautious test | Battery, or battery + PV |
| Self-consumption | SAM heuristic that minimizes grid exchange | Battery + PV |
| Backup mode | Holds an 80% minimum charge for outages | Any |
| Custom hourly state of charge | Follows an uploaded profile | Any |

Some options appear only when the selected technologies support them. For the look-ahead, peak-shaving and self-consumption options, REopt first sizes with perfect foresight, then re-evaluates with the chosen dispatch. That second step ignores resilience and emissions goals and may return infeasible. Fixing battery and PV sizes shortens these runs.

**Good practice**: run cost-optimal, then a look-behind or one-day look-ahead case at the same sizes. The NPV gap shows how much savings depend on perfect forecasting.

## Wind

**Pays when** the resource is strong and turbines are large.

- The size class picks a representative turbine (2.5, 100, 250 or 2,000 kW) with its own hub height. Default is Commercial.
- Generally assumes a single turbine. Local obstacles are not modeled and can sharply cut output.
- US resource data is from the WIND Toolkit, 2012. Confirm with onsite measurement before going further.

## CHP

**Pays when** electricity is expensive relative to gas ("spark spread") and the site has a large, steady heat load for many hours.

- Needs a central heating plant to tie into. Heating distribution, a building and new fuel supply are not costed.
- Choose existing boiler type: **Hot water or Steam**. Steam disables Hot Water Storage and adds the steam turbine option. Mixed systems cannot be modeled.
- The default prime mover is a reciprocating engine, switching to a combustion turbine for large loads (average boiler fuel above about 27 MMBtu/hr hot water, 7 MMBtu/hr steam).
- Defaults assume natural gas and one unit. Changing the fuel does not change cost or efficiency.
- For several smaller units, lower the minimum electric loading.
- Default maintenance downtime gives 95% availability for engines and 97% for the others.
- Dispatch can be cost optimal, electrical load-following or heating load-following. Heating load-following can be infeasible if surplus power has nowhere to go.
- **Existing CHP** can be entered and appears in the BAU case.
- Check the federal incentive. The default is 0%.

**Dual fuel CHP** (added December 2026). Select "dual fuel" as the CHP fuel type under Utilities > Fuel Costs, then choose when fuel 2 is used:

| Option | Fits |
|---|---|
| Volume/energy limit per day, week or month | A steady supply that can be stored, such as digester biogas |
| Rate limit in any hour | A supply that cannot be stored |
| Fuel switching in a future year | A planned change, such as natural gas to hydrogen |

- The fuel 1 limit is a maximum, not a requirement. REopt uses whichever fuel is cheaper, so a costly fuel 1 may go unused.
- Enter both costs in today's dollars. Each escalates from year 1, including years before a switch.
- Efficiency, capacity and cost are the same for both fuels. Adjust them if fuel 2 would derate the unit.
- Digesters, storage and gas cleanup are not costed. Add them to the CHP installed cost.
- **Renewable percentages use fuel 1's renewable content only.** Enter a biogas supply as fuel 1.
- Fuel limits are not applied during a modeled outage. Fuel switching is not available with existing CHP.

**Reading a CHP result**: low running hours or little heat recovery means the unit is mostly shaving demand. That is mathematically optimal but unusual to operate. Point it out.

## Prime Generator

The same model as CHP with no heat recovery and 75% of the CHP default cost. Cannot be selected together with CHP. Unlike a backup generator, it runs while grid-connected.

## Backup Generator

Appears only with the Resilience goal in a grid-tied run. A diesel unit that serves outages. $650/kW assumes outage-only use; about $800/kW is typical if it may run in parallel with the grid. Fuel is not resupplied once the entered reserve is used.

## Thermal storage and absorption chiller

- Storage pays when heat or cooling is made at a different time from when it is needed.
- Hot Water Storage needs a hot water system and is offered under CHP.
- Chilled Water Storage needs a central chilled water plant.
- The absorption chiller turns heat into cooling and **adds** to the heating load. It works best with surplus CHP heat, high power prices and a large cooling load.

## Geothermal heat pump (GHP)

- **Go or no-go.** GHP is sized by simulation to serve the whole heating and cooling load, or the part allowed by a maximum size. REopt decides only whether to buy it. "Require GHP purchase" forces it.
- Two configurations: distributed water-to-air (WAHP, adds a building loop) or central water-to-water (WWHP, assumes loops exist).
- **Hybrid GHX** adds a boiler or cooling tower to shrink the bore field when loads are unbalanced. Offered when the heating to cooling ratio is between 0.1 and 10.
- Space heating and cooling only, unless the domestic hot water box is ticked. For a custom or flat heating load, REopt splits fuel 50/50 between space heating and hot water. If the entered load is all space heating, tick the box.
- Efficiency thermal factors credit removing VAV reheat. For a non-VAV building use 100%.
- Bore field residual value is credited (50-year life by default).
- **Ground thermal conductivity drives cost.** Run a sensitivity, and test the ground before design.
- There is no input for bore field area. Check that the boreholes fit.

## Air-source heat pump (ASHP)

| Configuration | Sized by | Backup |
|---|---|---|
| 1 Hybrid heating (default) | Cost-optimal | Existing boiler |
| 2 Full replacement heating | Forced to full load | Electric resistance |
| 3 Hybrid heating and cooling | Cost-optimal | Existing boiler and chiller |
| 4 Full replacement heating and cooling | Forced to full load | Electric resistance |

- Use 2 or 4 for packaged rooftop units.
- Configurations 2 and 4 are **forced**, so a negative NPV is common and is not an error. Compare against real boiler and chiller replacement cost.
- Hybrid runs have a minimum non-zero size as a percent of full capacity. Check the form for the current value.
- Resistance backup applies below 10°F by default.
- Forcing a minimum size does not force the unit to run, unless "Force ASHP to maximize thermal production" is ticked. When gas is cheap, REopt may prefer the boiler.
- The ASHP water heater is a separate add-on for domestic hot water.

## Concentrating solar thermal (CST)

Parabolic troughs for high-temperature process heat, usually with high-temperature storage. Serves the process heat load by default. For space heating or hot water, heat pumps are usually cheaper.

---

<!-- references/troubleshooting.md -->

# Troubleshooting

## The run will not finish

**Timeout**
1. Raise **Solver optimality tolerance** (Site > Advanced inputs) to 2–3%, up to 5%.
2. Remove technologies that are clearly not competitive.
3. Narrow the size ranges.
4. For peak-shaving, look-ahead or self-consumption battery dispatch, fix battery and PV sizes.
5. For CHP, keep 50% load efficiency equal to 100% load efficiency.
6. After it solves, bound sizes near the answer and rerun at a lower tolerance.

Higher tolerance means a less exact answer. At 3%, NPV can be off by up to about 3% of total life cycle cost, which can be larger than the NPV itself.

**Infeasible** means no system can meet every requirement. Look for conflicts:

| Conflict | Fix |
|---|---|
| Minimum size does not fit land, roof or interconnection limit | Lower the minimum or raise the limit |
| Outage must be served but technologies are capped, or no generator or battery is allowed | Add a technology, raise the maximum, cut critical load or duration |
| Fuel reserve too small for the outage | Raise the reserve or add other sources |
| Generator minimum turndown too high for small critical loads | Lower the turndown |
| Heating load-following CHP with surplus power and no export or battery | Allow export, add a battery, or use cost optimal |
| Renewable or emissions target out of reach | Lower the target or remove size caps |
| Heuristic battery dispatch with a resilience or emissions goal | Use Cost Optimal |
| Capital cost maximum too low, or minimum too high | Relax it |

Quick test: remove constraints until it solves, then add them back one at a time.

## Input errors

| Symptom | Likely cause |
|---|---|
| Load file rejected | Not 8,760 / 17,520 / 35,040 rows, blank cells, extra header rows, or not .csv |
| Load looks 2 or 4 times too small | kWh per interval entered instead of kW |
| No rates found | Location outside the US or no URDB coverage. Use a custom rate or URDB label |
| Cooling exceeds electric load | Cooling energy too high or COP too low for those hours |
| PV station radius message | Increase the search radius |
| Solar data over 200 miles away | Acknowledge the warning, and treat PV output as rough |
| Cannot edit a custom rate or critical load | Already used in a run. Copy it |
| Cannot delete a load profile | Delete the evaluations that use it first |
| Detailed rate, load builder or portfolio unavailable | Log in |
| Hot Water Storage missing | Boiler type is Steam |
| CHP and Prime Generator will not both stay selected | By design. Run them separately |
| Backup Generator missing | Select the Resilience goal |

## Results that surprise people

**"It recommended nothing."** Nothing beat the utility. Check the tariff (blended or flat?), export compensation, incentives, tax rate and technology cost. To see how far off a technology is, force a modest size: the negative NPV is the gap to close.

**"No battery."** Usually no demand charge or little time-of-use spread, or a flat simulated load with no peaks to shave.

**"A huge battery."** Almost always resilience: high critical load, long outage, no generator, or a low-renewables outage window. Lower the critical load factor to what is truly critical, or allow a generator.

**"NPV is negative."** See the NPV section in `results.md`. Check for forced sizes, outages, targets or full-replacement heat pumps.

**"Payback is 0 years."** With a negative NPV this means no payback.

**"The PV is bigger than my roof."** Space was unlimited, a placeholder such as 1,000,000 acres was used, or land was left available. Set the space option and area. To limit PV to a roof, choose Roofspace only.

**"PV output is below my installer's estimate."** REopt reports the lifetime average after degradation. Also compare array type, tilt, losses, and DC versus AC rating.

**"Our BAU electric bill is $0."** A grid-tied site always has a bill, so the rate failed to load or has only demand charges. All savings and sizes from the run are unreliable. Choose a different URDB rate, or enter Annual or Monthly energy and demand rates.

**"BAU cost does not match our bills."** Wrong or outdated rate, missing riders or taxes, wrong load year, or a simulated load. Fix it before using the results.

**"Old and new runs disagree."** Default values change with releases. Compare both Defaults tabs. Announcements: https://github.com/NatLabRockies/REopt-Analysis-Scripts/discussions/categories/announcements

**"The heat pump is installed but barely runs."** Its size was forced, not its operation. The boiler was cheaper in those hours.

**"The size changed slightly on a rerun."** Several designs can fall within the solver tolerance. Small differences are not meaningful.

## Getting human help

- User forum: https://github.com/NatLabRockies/REopt-Analysis-Scripts/discussions
- Email: reopt@nlr.gov
- Include the results link (if it can be shared), the evaluation name, and what was expected.

---

<!-- references/worked-example.md -->

# Worked example: a great-looking result that needs checking

This is the web tool's public **sample site**: a simulated hospital in San Francisco, evaluated for PV, battery and CHP.
Results page: https://reopt.nlr.gov/tool/results/82278dc8-2eea-4992-9b30-377672fd21fe

Use it for the shape of the reasoning. Never reuse its numbers for another site.

**User asks:** "REopt says $10.8 million in savings and a 5-year payback. Should we go ahead?"

## What the page showed

**Inputs tab**: Cost Savings goal only. Simulated hospital load, 7,752,817 kWh/yr, with heating fuel of 12,242 MMBtu/yr. Rate: PG&E E-19 Option R (Secondary). Gas $9.00/MMBtu for boiler and CHP. Land available: 1,000,000 acres. **CHP maximum 300 kW.** PV and battery sizes not limited.

**Defaults tab**: no compensation for exports, 25 years, 5.86% discount rate, 26% tax rate, 1.0% solver tolerance, perfect-foresight battery dispatch.

| | BAU | Financial | Difference |
|---|---|---|---|
| PV | 0 | 4,525 kW-DC | |
| Battery | 0 | 1,295 kW / 9,659 kWh | |
| CHP | N/A | 300 kW | |
| Grid electricity, kWh/yr | 7,752,817 | 835,458 | −6,917,359 |
| Year 1 energy cost | $972,385 | $103,328 | −$869,056 |
| Year 1 demand cost | $986,972 | $190,728 | −$796,245 |
| Year 1 boiler + CHP fuel cost | $110,181 | $166,244 | +$56,063 |
| Year 1 O&M | $0 | $251,604 | +$251,604 |
| Upfront capital, before incentives | $0 | $11,428,421 | |
| Total life cycle cost | $26,557,907 | $15,785,096 | −$10,772,812 |
| NPV | $0 | $10,772,812 | |
| Payback / IRR | N/A | 5.3 yrs / 17.5% | |

Also shown: PV curtailment 937,115 kWh/yr. CHP capacity factor 51%, thermal utilization 95%.

## The reasoning

1. **What was limited?** Only CHP, at 300 kW, and REopt chose exactly 300 kW. A result sitting at its limit means the limit is binding, so more CHP might lower cost further. PV and battery were free, so their sizes are REopt's own choice.
2. **Does it add up?** Capital $6,065,984 + O&M $3,143,909 + electricity $3,920,667 + fuel $2,654,534 = $15,785,094, which matches the total.
3. **Where do savings come from?** Year 1 bill savings are $1,665,301. About 52% is energy and 48% is demand. The demand half depends on the battery and CHP hitting every peak, with perfect foresight.
4. **What got worse?** Gas use rises by about 6,200 MMBtu/yr, because CHP burns more than the boiler saves.
5. **Will it fit?** 4,525 kW-DC needs about 27 acres of land (× 6 acres/MW) or 452,500 ft² of roof (÷ 10 W/ft²). The land entry of 1,000,000 acres never limits anything. The reference hospital has 241,351 ft² over five floors, so its roof is roughly 48,000 ft². **This is the biggest problem with the result.**
6. **Is the rate right?** The load chart peaks at about 1,427 kW. Schedule E-19 is for customers of roughly 500–999 kW, and Option R is only for sites with qualifying onsite generation or storage. A hospital with no onsite system could not use it, yet REopt applies the same rate to BAU. So both the rate and the BAU cost need checking.
7. **Is energy being wasted?** 14% of PV output is curtailed, because exports earn nothing in this run.
8. **What does it not say?** Resilience was not selected, so the page gives no evidence that this system survives an outage.

## A good answer

> **Not yet. The economics look strong, but this version probably can't be built as sized.** REopt found an NPV of $10.8 million, a 5.3-year payback and a 17.5% IRR. Two inputs need fixing before those numbers mean much:
>
> 1. **Space.** The 4,525 kW of solar needs about 27 acres of land or 450,000 ft² of roof. The run allowed 1,000,000 acres, so REopt never had to consider this. A city hospital will likely have a small fraction of that.
> 2. **The electric rate.** Your modeled peak is about 1,430 kW, but E-19 is meant for roughly 500–999 kW customers, and Option R requires onsite generation or storage. Your business-as-usual cost may be based on a rate you couldn't have today. Check your bill or ask PG&E.
>
> **What drives the savings:** about half is lower energy cost and half is lower demand charges. The demand half assumes the battery predicts every peak perfectly, so expect less in practice. Gas use goes up, by about $56,000 in the first year.
>
> **I'd run these next:**
> 1. Under Site, enter your real roof and land area.
> 2. Under Utilities, use the rate on your bill, and upload a year of interval data in place of the simulated hospital.
> 3. Raise or clear the 300 kW CHP maximum. REopt chose the full 300 kW, so the cap may be holding it back. If the cap is a real limit, keep it.
> 4. Fix the sizes and try a battery dispatch option without perfect foresight. Those options work only with battery, or battery and PV, so leave CHP out of that test.

## Why it works

- Answers the question first, with a clear "not yet" and the reason.
- Checks inputs before praising outputs.
- Turns a size in kW into something the user can picture.
- Spots the binding limit and says which test would settle it.
- Gives next runs as exact fields to change, without predicting their numbers.

## If the case is different

- **Negative NPV or a resilience run**: compare the Financial and Resilience cases first. See `results.md`.
- **Minimum = maximum on a size**: REopt priced the user's choice. It did not recommend it.

Rate facts above are from the [PG&E E-19 schedule](https://www.pge.com/tariffs/assets/pdf/tariffbook/ELEC_SCHEDS_E-19.pdf) and URDB, checked 2026-12-21. Tariffs change, so confirm the current rules.
