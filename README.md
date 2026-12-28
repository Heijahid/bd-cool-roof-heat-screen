# BD Cool Roof Heat Screen
Screening tool: how a reflective (cool) roof coating cuts absorbed solar heat, top-floor temperature, AC electricity and payback for Bangladesh buildings.
## Method
Absorbed-solar reduction = area × solar × days × Δalbedo; indoor heat via a screening transfer factor scaled by roof U-value; electricity = indoor heat / AC COP. Monte Carlo over solar, achieved albedo and tariff; synthetic building ranking.
## Example
Default 120 m², albedo 0.25→0.75: see `python coolroof.py`.
## Limits
Illustrative/synthetic defaults, screening only — not energy modelling or professional design. Verify albedo ageing, insulation, shading and tariffs locally.
## Run
`python coolroof.py` · tests: `pytest -q` · live demo: https://heijahid.github.io/bd-cool-roof-heat-screen/
