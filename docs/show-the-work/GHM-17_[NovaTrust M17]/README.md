# GHM 17 · NovaTrust M17 | Security questionnaires

*Synthetic portfolio exercise · Development evidence*

## 1. Name the job

**Cloudflare, Customer Security Compliance Specialist**  
[Original job posting](https://boards.greenhouse.io/cloudflare/jobs/8311164) · [Related posting · Braintrust](https://speedrun-talent-network.com/jobs/grc-engineer-braintrust-fe7f5626)  
Get Hired Month · Project 17

## 2. What the job asks for

Prepare cited questionnaire responses and measure where automated drafting needs expert review.

## 3. What I built

I ran 50 fictional questions through a phrase-based retriever. Forty drafts have matching citations and ten questions triggered abstention.

- [Drafts, citations and abstentions](artifacts/questionnaire.draft.json)
- [Fictional policy excerpts](artifacts/knowledge.json)
- [Human grading logic](https://github.com/richard-dor/novatrust/blob/f6116235cf02f40415de2f3a8ea041697cb27a8c/development/questionnaire/grade.py)
- [Verification tests](https://github.com/richard-dor/novatrust/blob/f6116235cf02f40415de2f3a8ea041697cb27a8c/tests/test_questionnaire.py)
- [Implementation](https://github.com/richard-dor/novatrust/blob/f6116235cf02f40415de2f3a8ea041697cb27a8c/development/questionnaire/draft.py)

**Evidence boundary.** Citation resolution was 40/40. Human accuracy and error categories remain unknown until all 50 are graded. No live model was evaluated.

**How to check it.** From the [repository](https://github.com/richard-dor/novatrust) root in a fresh Python 3.12 virtual environment, run the following commands with a clean working tree.

```sh
git fetch origin refs/pull/24/head
git checkout --detach f6116235cf02f40415de2f3a8ea041697cb27a8c
python -m pip install -r requirements-ci.txt
python -m pip install --no-build-isolation .
python -m development.questionnaire.draft
python -m unittest discover -s tests -p 'test_questionnaire.py'
```

Development snapshot · [f6116235](https://github.com/richard-dor/novatrust/commit/f6116235cf02f40415de2f3a8ea041697cb27a8c)

## 4. A picture is worth a thousand words

![Customer questions · Policy excerpts · Topic matching · Cited drafts · Human review](artifacts/system.svg)

## 5. Defensible business value

A reviewer can inspect the proposed source immediately and focus first on the ten unanswered questions.

## 6. Real-world production considerations

Require independent labels tied to the exact batch and source edition. Track incomplete, unsupported and wrong-source responses separately.

## 7. Lessons learned

A citation can point to the right paragraph and still miss the question. I would never use citation rate as answer accuracy.
