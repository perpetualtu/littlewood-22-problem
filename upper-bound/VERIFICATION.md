# Verification scope

The authoritative TeX and 10-page PDF are byte-for-byte copies of the September 30, 2026 manuscript checked against the project's revision manifest. The two Python scripts and recorded results are also preserved byte-for-byte. The public README files were updated for this package's file layout.

The project recorded internal independent AI-assisted mathematical reviews of the analytic argument. This release does not claim external peer-review confirmation, complete formal verification, or an independently established priority result.

`verify_logfree.py` uses seed 20260908. Its recorded checks include 818 integer parameter cases, 53,790 scales, 11,312 floating-point phase cases, 1,000 floating-point block identity cases, and 980 finite Littlewood--Offord cases with at most 12 Bernoulli variables. `check_multiscale_budget.py` adds exact finite integer regressions and explicitly separated floating-point illustrations.

Exact arithmetic verifies only the tested finite instances. Floating-point residuals depend on platform and are diagnostic observations. Neither script establishes all parameter cases, all weights, or all real angles. The paper supplies the analytic proof for the universal statements.

The separate Lean archive is intentionally absent from this package. Its conditional theorem assumes `MultiscaleWitnessBound`; it does not prove the small-band estimate or the complete upper-bound theorem.
