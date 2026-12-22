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
