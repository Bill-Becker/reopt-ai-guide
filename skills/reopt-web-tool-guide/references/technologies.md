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
