# M26 • Drafting assistant review exercise

A security reviewer can try the [questionnaire](questions.csv) and
[rubric](rubric.md) without sending a prompt or contacting a vendor.
This development exercise is separate from the installed application.

From the repository root run

```sh
python -m unittest discover -s development/vendor -v
cd development/vendor
python - <<'PY'
from score import read, score
questions = read("questions.csv")
rows = [dict(question_id=q["question_id"], rating="UNKNOWN") for q in questions]
print(score(questions, rows))
PY
```

The example returns zero credit, zero resolved weight and a rejection.
A reviewer supplies one rating per ID for a single offering. The helper
checks the supplied rubric against the checked-out CSV. Use a trusted
revision. Evidence quality, offering identity, scope and applicability
require separate review. Inputs are synthetic. No vendor conclusion,
procurement decision, model call or approval is included.
