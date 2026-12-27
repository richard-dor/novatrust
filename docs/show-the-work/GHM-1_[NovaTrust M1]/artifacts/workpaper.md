# M01 · ITGC Testing Kit

An assurance analyst needs a consistent way to sample IT general controls,
record exceptions and show what changed after remediation. This interpretation
of the GHM testing exercise pairs manual procedures with ten executable checks.

**[Open the testing workbook](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/workbook.md)** · [Download CSV](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/workbook.csv) · [Request evidence](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M04.md)

## Conduct a review

1. Save a working copy of the CSV. Record the reviewer, assessment window,
   population source and rationale for each sample. Use the asset and control
   IDs to find the subject and owner in the [request register](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/samples/requests.md).
2. Request the named artifact and perform the manual procedure. Record the
   observed condition and a reference to the dated original. The included
   values simulate those observations. The engine cannot inspect raw tickets,
   logs or endpoint configurations.
3. Compare the observation with the objective. Record PASS for a met condition,
   FAIL for a contrary observation and UNKNOWN when evidence is absent or stale.
   Invalid structure stops the run. Escalate unresolved findings to the owner
   and assess the associated [risk](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M05.md).
4. Retain the initial result. Reperform the same procedure after the owner
   submits new evidence. Record reviewer, date and disposition separately.

## Replay the automated example

After [installation](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/README.md), run from the checkout root.

```sh
novatrust
novatrust --remediate --output outputs/after
```

Open `results.json` in each printed directory. In the first run, E11 shows
A01 still enabled for departed P012. The second run simulates disabling A01
in memory. CTL01 moves from FAIL to PASS. The remaining nine results stay
unchanged, including the missing retention record. See the [access review](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/M03.md).

The shared [evaluator](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/src/novatrust/core.py) processes one subject per
control at a fixed date. [Verification](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/verification.md) checks both workbook
columns against CLI execution. Population sampling and independent sign-off
remain manual. [Catalog](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/README.md)

[Sampling decisions, findings and open storage exception](https://github.com/richard-dor/novatrust/blob/b9dd118bf67602433a164e45bc2fdca11582b310/docs/capabilities/itgc/README.md)
