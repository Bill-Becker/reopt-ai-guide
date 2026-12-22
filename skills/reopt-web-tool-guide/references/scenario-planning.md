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
