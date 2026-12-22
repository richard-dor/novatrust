# M17 · Prepare evidence for a customer questionnaire

A reviewer needs to see which claims have a source and which require
follow-up. This development exercise uses [50 original questions](questions.txt)
and a [fictional knowledge base](knowledge.json). The knowledge statements
are training examples without policy approval. No external questionnaire
content or model service is used.

Run from the checkout root with dependencies installed.

```sh
PYTHONPATH=src python -m development.questionnaire.draft
PYTHONPATH=src python -m unittest discover -s tests -p test_questionnaire.py
```

The [retriever](draft.py) looks for a single known topic. It returns a
verbatim excerpt and JSON key or abstains on absent, ambiguous or missing
sources. A topic match is a lead for review. It cannot establish that the
excerpt answers every part of the question.

## Review the batch

Forty drafts reference existing excerpts. Ten questions have no match.
Citation coverage is 40/50 across all questions and 40/40 among drafts.
All 50 require review. No answer has been approved or sent.

An independent reviewer should check the scope, relevant edition and
support for each claim, including abstentions. Use one label per question.
Use correct for a supported response or justified abstention, unsupported
for a claim lacking evidence, incomplete for partial coverage, wrong_source
for a mismatched citation and missed_answer for an unnecessary abstention.
Keep actual grading outside the public repository.

The [scorer](grade.py) accepts the rows from run() and a review object
with batch equal to batch_id(rows) and labels containing id and grade.
It regenerates the batch from this checkout before scoring. Swapping in
a real excerpt from a different topic and recomputing the submitted hash
still fails. To reproduce a historical review, use its original revision.
The scorer rejects incomplete or repeated IDs. A hash detects
batch drift but cannot authenticate a reviewer. Accuracy remains unknown
until the full set is independently graded. Scoring grants no approval.

## What I would do differently in production

Have policy owners approve versioned sources and enforce access checks
before retrieval. Use a separate test set written by customer assurance
staff. The extra review cost helps detect plausible but irrelevant answers.

## Lessons learned

The [tests](../../tests/test_questionnaire.py) show that a question about
both backups and MFA cannot be answered safely by selecting the first
matching topic. The test labels exercise arithmetic only. Delivery and
verification are partial. External questionnaire rights, live model
evaluation, human grading and shipping remain outstanding.
