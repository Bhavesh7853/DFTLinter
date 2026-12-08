# Development Environment

## System Configuration

- Platform: Windows with Ubuntu WSL
- Operating System: Ubuntu 24.04.3 LTS
- Architecture: x86_64
- Python: 3.12.3
- Git: 2.43.0
- GNU Make: 4.3
- GitHub CLI: 2.45.0

## Python Dependencies

- anytree: 2.13.0
- tomli: 2.5.0

Dependencies are installed inside a Python virtual
environment and recorded in requirements.txt.

## Verible

Version: v0.0-4023-gc1271a00

Commit timestamp: 2025-08-29T09:25:59Z

Installation directory: ~/tools/verible

Source:
https://github.com/chipsalliance/verible

## Reference Implementation

Repository:
https://github.com/AsFigo/svalint

Reference commit:
f794fa4b1e30bd4f7f8b70bc1097a01ad177fbfb

Working tree status: Clean

The reference repository is maintained separately
from the DFTLinter project.

## Verification Status

Python, dependencies, Verible, Git and Make
have been successfully verified.

SVALint baseline execution produced an unexpected
violation that requires further investigation.

## Reinstalling Python Dependencies

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
