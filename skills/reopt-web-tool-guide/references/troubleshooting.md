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
