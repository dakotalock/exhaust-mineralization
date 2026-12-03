# Can waste concrete mineralize CO₂ from ordinary building exhaust?

**Research note | 3 December 2026 | Hypothesis and synthetic calculations, not measured removal**

Test an outdoor, independently powered sidestream treating air already being exhausted from an occupied building. Contact it with an existing stream of concrete recycling residue, then verify that more carbon ends up in a durable mineral than under normal handling. There is no regenerative sorbent, CO₂ concentrator, or intentional change to building ventilation in this proposal.

**Decision result.** At 25 °C and 101.325 kPa dry pressure, each 1 ppm-equivalent of CO₂ uptake is about 1.80 mg per actual m³ of gas. With 55% incremental fan efficiency and electricity at 0.40 kg CO₂e/kWh, every **50 Pa** of added resistance costs **5.62 ppm-equivalent** before any other costs. With an illustrative 20 ppm-equivalent of passive carbonation and 10 ppm-equivalent of other project emissions, the reactor must beat **35.62 ppm-equivalent** of gross, verified mineral uptake at 50 Pa. At 200 Pa it must beat **52.46 ppm-equivalent**. A hypothetical 50 ppm gross uptake therefore passes at 50 Pa and fails at 200 Pa. With those inputs the zero-net pressure budget is 178 Pa. None of the assumed uptake or emissions values is a concrete performance measurement.

| Added resistance | Fan cost, ppm-equivalent | Gross break-even, ppm-equivalent | Net if gross uptake is 50 ppm-equivalent, kg CO₂e per 1,000 m³ |
| ---: | ---: | ---: | ---: |
| 25 Pa | 2.81 | 32.81 | +0.031 |
| 50 Pa | 5.62 | 35.62 | +0.026 |
| 100 Pa | 11.23 | 41.23 | +0.016 |
| 200 Pa | 22.46 | 52.46 | −0.004 |

50 ppm of uptake corresponds to about 5% of carbon in a 1,000 ppm feed, or 5.9% at 850 ppm. These are demand targets, not estimated conversion efficiencies. At 850 ppm the 50 Pa example's 35.62 ppm threshold is approximately 4.2% of feed carbon. These concentrations are illustrative scenario brackets, not targets for managing building air quality.

## Carbon ledger

Use the same dry-gas reference for all mass-per-volume terms. Define:

- V: actual gas volume treated, with volume basis and reference conditions stated. For variable conditions calculate dry-gas molar volume per interval.
- U: gross CO₂ verified as newly stored in a stable mineral phase on the treated material, after subtracting its time-zero inorganic carbon and excluding any preexisting carbonate transfer. Account for material losses.
- B: newly stored CO₂ in the actual no-project pathway for matched starting material at the same accounting horizon. Express it per project's treated volume only to present a common denominator; a passive control need not have forced airflow.
- N: incremental nonfan emissions in kg CO₂e (handling, transport, consumables, water, final fate and anything else that differs from the baseline).
- e: marginal or explicitly scenario-based electricity intensity, kg CO₂e/kWh.
- η: incremental wire-to-air efficiency. Prefer independent measurement of incremental electrical power in a real test, including leakage, filter loading and standby power rather than relying on nominal fan ratings.
- Δp: whole added path pressure loss in Pa, including ducts, containment and filters. For a dedicated outdoor branch, count its full incremental power.

For constant operating conditions, FanEmissions = e V Δp/(3,600,000 η). Net benefit = U − B − N − FanEmissions. At variable conditions meter electrical energy and apply a matched time-dependent factor, or integrate e(t) Q(t) Δp(t)/(3,600,000 η(t)) over seconds, with Q in m³/s. No-project and treatment must have comparable services and final material disposition. Do not assume avoided cement manufacture. No tax-credit, offset, or removal eligibility is implied.

At a reference dry pressure and temperature, K = M_CO2 p_dry /(RT) × 10⁻⁶ kg/m³ per dry ppm. Any mass per volume can be expressed in equivalent ppm by dividing by K. At fixed conditions the signed zero-net pressure budget is therefore:

    Δp* = 3,600,000 η K (gross_ppm_eq − baseline_ppm_eq − nonfan_ppm_eq) / e

A nonpositive budget at positive electricity intensity means no positive pressure drop can pass the screen. This is a mass/energy identity under the stated accounting assumptions, not a sorbent law. It does not say what any concrete particle size, geometry or RH will actually deliver.

## Three separate questions to test

1. **Does exhaust enrichment help the mineral chemistry?** Split lots of existing screened concrete residue between outdoor-air and exhaust-like gas streams, matched for temperature, RH, flow, and cartridge geometry in a controlled lab. Use measured site traces to define scenarios; do not extrapolate results at percent-level CO₂ to ~0.1%. Then replay the real exhaust humidity trajectory separately so enrichment and moisture are distinguishable. Run inert/no-residue gas blanks. Test existing coarse fractions before considering any processing. Reactor flow, particle size and packing should be reported, not optimized against a short initial slope.
2. **Does resistance cancel the gain?** Compare identical masses and residence times where possible; otherwise report throughput, residence time, verified storage, and measured fan power for every run. Plot durable uptake per kilogram and per area and net benefit per treated volume. A shallow or parallel bed could beat a deeper one even if gross uptake falls. A 1-percentage-point change in water vapor can shift a 1,000 ppm wet-basis reading by about 10 ppm at fixed dry mole fraction. That exceeds the example's 5.62 ppm fan term. Meter each side's molar dry-gas flow, verify dry-basis CO₂ with calibrated instruments, correct for leaks and non-steady gas holdup, swap analyzers or multiplex a single calibrated analyzer, and require carbon balance with the solid. Do not call a humidity-driven gas signal uptake.
3. **Is the gain additional, or merely earlier?** Keep a same-lot normal-handling control in the relevant real disposition (such as the actual stockpile-to-reuse pathway), not just a lab blank. Measure both treatment and control at a shared near-term endpoint and again after matched aging or documented reuse. If the control catches up within uncertainty, report accelerated carbonation, not a durable extra tonne. Count any dissolved or particulate export and credits claimed in the material's later use only once. Under variable exhaust and grid conditions, simulate a bypass on held-out traces; do not assume skipping hours preserves throughput or future mineral capacity. Evaluate always-on, bypass, and no-project counterfactuals using the same material mass and endpoint.

### Falsification and safety

- First verify a gross CO₂ balance across the lab test boundary and independent gain in solid inorganic carbon (e.g. acid-evolution TIC with reference standards). Measure moisture independently. Confirm the mineral phase and storage pathway; temporary aqueous CO₂ or weight gain is insufficient. Analyze split-lot replicates using confidence intervals across independent lots/runs, not thousands of autocorrelated sensor points.
- Preregister a **pass** only if an uncertainty-aware lower bound on U − B − N − FanEmissions is positive at the defined endpoint. A nonpositive upper bound is a **fail**; an interval straddling zero, missing accounting terms or lack of mineral confirmation is **inconclusive**. Independently test the endpoint against future baseline catch-up.
- Laboratory study first. No occupied-building duct modification, no reduction of ventilation and no exposure to concrete dust or alkaline runoff. Any later pilot needs a facilities/occupational-safety review and physically isolated outdoor containment. Avoid combustion/industrial exhaust mixtures for this hypothesis. Assess attribution separately: exhaled and background CO₂ can be mixed; the screen treats stored CO₂ as a quantity, not as a verified climate credit. Exclude combustion-derived carbon from removal claims or account for it separately as avoided emissions.

## Prior art and what is new here

Both halves have prior art. [Kashkouli et al., ORNL rooftop exhaust capture demonstration](https://doi.org/10.1016/j.enbuild.2024.114966) demonstrates a building exhaust capture concept; [a KIT design study](https://doi.org/10.1016/j.jcou.2026.103351) compares building air as a DAC feed. [Persily's NIST indoor CO₂ metric](https://doi.org/10.1111/ina.13059) shows why building concentration depends on occupancy and ventilation. [Atmospheric carbonation of hardened cement fines](https://www.sciencedirect.com/science/article/pii/S0958946524003044) demonstrates mineralization at atmospheric CO₂ for a model material; [recycled-fines accelerated experiments](https://www.sciencedirect.com/science/article/pii/S0950061823009996) use much higher CO₂ concentrations. [EP3581257A1](https://patents.google.com/patent/EP3581257A1/en) describes recycled concrete fines for exhaust gas cleaning, including industrial exhaust examples. The narrower research contribution proposed here is the paired low-concentration experiment and a pressure-drop kill criterion tied to same-lot passive carbonation and total incremental emissions. This targeted scan establishes overlap, not priority or freedom to operate.

## Reproduce

Python 3.10+; no external dependencies.

    python3 screen.py
    python3 -m unittest -v

[scenarios.csv](scenarios.csv) contains 864 synthetic scenarios, not experimental data. A negative signed pressure budget means the nonfan ledger fails before any fan is added. Default grid intensities and efficiency are sensitivity assumptions, not site data.
