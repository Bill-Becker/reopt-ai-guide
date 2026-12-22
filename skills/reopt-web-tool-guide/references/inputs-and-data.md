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
