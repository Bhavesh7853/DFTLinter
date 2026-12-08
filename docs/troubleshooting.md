# Development Troubleshooting

## Issue 1: WSL Already Installed

Problem:
WSL installation returned ERROR_ALREADY_EXISTS.

Resolution:
Used the existing Ubuntu WSL installation.

Status: Resolved.

## Issue 2: Linux Commands in PowerShell

Problem:
Linux sudo commands were initially executed
inside Windows PowerShell.

Resolution:
Opened the Ubuntu WSL terminal and executed
the installation commands there.

Status: Resolved.

## Issue 3: Verible Command Not Found

Problem:
Verible was not available in the shell PATH.

Resolution:
Installed the Linux x86_64 Verible release and
added its binary directory to PATH.

export PATH="$HOME/tools/verible/bin:$PATH"

Status:
Verified in the current shell. Persistence across
new terminal sessions remains to be checked.

## Issue 4: GitHub Authentication Failure

Problem:
GitHub rejected password-based Git authentication.

Resolution:
Installed GitHub CLI and configured HTTPS
authentication using browser-based authorization.

Status: Resolved.

## Issue 5: Browser Launch Failure in WSL

Problem:
GitHub CLI could not automatically open a browser.

Resolution:
Manually opened the GitHub device login page
in the Windows browser.

Status: Resolved.

## Issue 6: Duplicate README Content

Problem:
Repeated terminal paste introduced duplicate
README content.

Resolution:
Removed the duplicated lines and committed
the correction.

Status: Resolved.

## Issue 7: SVALint Baseline Failure

Problem:
The reference passing example sva_naming_p.sv
reported one unexpected error.

Rule ID:
REUSE_NO_ONE_LINER_FAIL_ABLK

The make all command returned Error 1.

Status:
Open. Root cause has not yet been established.
Requires investigation and mentor notification.
