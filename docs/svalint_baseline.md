# SVALint Baseline Investigation

## Objective

Verify the SVALint reference installation and investigate
an unexpected violation in its passing example.

## Reference

Repository: https://github.com/AsFigo/svalint

Commit: f794fa4b1e30bd4f7f8b70bc1097a01ad177fbfb

## Initial Observation

Command: make all

The passing example sva_naming_p.sv reported
one unexpected error.

Rule ID: REUSE_NO_ONE_LINER_FAIL_ABLK

Make exit code: 2

## Root Cause

The passing example uses a single-line else action
without a begin/end block.

The corresponding lint rule requires begin/end.

## Controlled Experiment

Two local copies of the reference example were created.
One was unchanged and the other used a begin/end block.

The upstream repository was not modified.

## Expected Results

Original: 1 error.
Corrected: 0 errors.

## Observed Results

| Parameter | Original | Corrected |
|---|---:|---:|
| Rules executed | 52 | 52 |
| INFO messages | 53 | 53 |
| Warnings | 0 | 0 |
| Errors | 1 | 0 |
| Exit code | 1 | 0 |

Both results matched the predictions.

## Reproduction

From the DFTLinter project root:

1. Create tests/baseline locally.
2. Copy sva_naming_p.sv from the reference repository.
3. Create a second copy.
4. Wrap the else action in a begin/end block.
5. Run both files using SVALint with the -t option.
6. Compare the violation counts and exit codes.

## Conclusion

The tested baseline failure is caused by an inconsistency
between the reference example and the lint rule requirement.

Adding begin/end eliminates the reported violation.

The installed reference tool operates successfully
for the tested examples.

## Licensing and Attribution

The SVALint README declares MIT licensing.
The source files contain SPDX copyright and MIT notices.

However, the referenced LICENSE file was not found
in the checked-out repository.

The copied experimental source files are retained locally
and excluded from this repository as a precaution.

## Status

Investigation: Completed.
Experimental verification: Passed.
Mentor notification: Pending confirmation.
Upstream source modification: None.
