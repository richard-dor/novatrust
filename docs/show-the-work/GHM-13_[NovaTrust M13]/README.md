# Cross-System Access and Conflicting Privileges

**NovaTrust · M13 · Get Hired Month #13** | [Original job posting](https://job-boards.greenhouse.io/anthropic/jobs/5250091008)

*Identity reconciliation · Separation of duties · Data quality*

Two directory identities point to one person with administrative access to both GitHub and Amazon Web Services (AWS). A reviewer examining either grant alone could miss the conflict. A second problem emerges when the owner of a different grant cannot be identified.

[Read the workpaper](artifacts/workpaper.md) · [Deliverables and evidence](#05-deliverables-and-evidence) · [NovaTrust](https://github.com/richard-dor/novatrust)

## 01. Professional context

**Anthropic · Staff+ Software Engineer, GRC Platform.** The GRC Engineering Club’s Get Hired Month project draws on this role. The assignment is to join HR, cloud, identity and source-control records to find incompatible access across systems.

The case uses synthetic records from Orion Dynamics, a fictional payments company. The employer supplied no operational data.

## 02. Business problem and requirements

The deployment owner needs to know who can change source code and administer its destination. A reliable answer depends on matching identities across providers while preserving records that cannot be matched.

## 03. Solution overview

I reconciled six synthetic grants across four assets with directory and workforce records. The report evaluates each applicable rule and preserves unknown outcomes where the evidence is incomplete.

## 04. Architecture and design decisions

![6 grants across 4 assets → 24 applicable checks → 5 failures · 3 unknown. U1 and U4 resolve to the same administrator.](artifacts/system.svg)

The join uses provider and asset to distinguish local account names. It then follows the directory subject to a person. Keeping unresolved subjects in the output makes missing ownership visible to the reviewer.

## 05. Deliverables and evidence

| Artifact | What to inspect |
| --- | --- |
| [Cross-system access reconciliation](artifacts/workpaper.md) | Find subjects U1 and U4 in the grant matrix. |
| [joins.json](artifacts/joins.json) | Trace each grant through the directory to a person |
| [Verification tests](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/tests/test_joins.py) | Inspect the checks on the reference example |
| [Implementation](https://github.com/richard-dor/novatrust/blob/d9033bb3927e010fc9552292056f839f0948bc3c/src/novatrust/joins.py) | Follow the decision logic |

## 06. How to explore and reproduce

**In a browser.** Find subjects U1 and U4 in the grant matrix. Both resolve to P005. Compare their separation results with U9, whose employment and directory status cannot be determined.

**With Python.** Use Git, Python 3.12 and a POSIX shell. The commands below create a fresh checkout of the [reviewed revision](https://github.com/richard-dor/novatrust/commit/d9033bb3927e010fc9552292056f839f0948bc3c). Installation requires internet access. The review runs locally without cloud credentials.

```sh
git clone https://github.com/richard-dor/novatrust.git
cd novatrust
git checkout --detach d9033bb3927e010fc9552292056f839f0948bc3c
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation --no-deps .
```

Run the reference checks from the repository root. These verify the underlying example. The written recommendations require human review.

~~~sh
python -m novatrust.joins
python -m unittest discover -s tests -p 'test_joins.py'
~~~

## 07. Results and business value

Twenty-four applicable checks yielded 16 passes, five failures and three unknowns. The reviewer can examine the two conflicting grants together, then pursue ownership, departure and authentication evidence separately.

## 08. Production considerations

Reconcile complete exports at a common cutoff and validate effective permissions, including inherited roles. The report uses static projections. A live collection pipeline and interactive access dashboard remain future work.

## 09. Lessons learned

I could change an identity link without changing the number of rows. Reconciling counts alone would have missed the change in who controlled both sides of deployment.
