# SVALint Reference Architecture Analysis

## Objective

Study the architecture of SVALint as a reference for developing an RTL-based DFT rule-checking tool.

## Reference Repository

Repository: https://github.com/AsFigo/svalint

Commit: f794fa4b1e30bd4f7f8b70bc1097a01ad177fbfb

## Framework Components

| Component | Responsibility |
|---|---|
| bin/svalint.py | Main entry point and CLI |
| src/af_lint_rule.py | Common rule interface |
| src/asfigo_linter.py | Parent linter framework |
| bin/verible_verilog_syntax.py | Verible parser wrapper |
| src/rules/ | Individual lint rule implementations |

## Parser Integration

SVALint uses Verible to parse SystemVerilog source code.

The parser wrapper provides methods for parsing individual files, multiple files and source strings.

Parsing options include syntax-tree generation, token generation, raw token generation and optional null-node filtering.

## Rule Architecture

Individual rules inherit from AsFigoLintRule.

Each rule has a rule identifier and an apply method that analyses parsed syntax data.

Rules can search syntax-tree nodes using their tags and report detected violations through the linter framework.

## Reference Rule Investigation

The STYLE_NO_CLK_WITHOUT_EDGE rule was examined as an example of syntax-tree-based clock-event analysis.

It searches event expressions within property declarations and assertion items.

This rule demonstrates a structural analysis approach relevant to future DFT rule development, although the rule itself is specific to SystemVerilog assertions.

## Observations

- Python rule files: 48
- Class declarations in rule files: 54
- Rules executed during baseline testing: 52

The difference between class declarations and executed rules has not been fully established.

## Proposed DFTLinter Architecture

1. Command-line interface.
2. RTL input validation.
3. Verible parser integration.
4. Python syntax-tree processing.
5. Common DFT rule interface.
6. Rule execution engine.
7. Configuration handling.
8. Violation reporting.
9. Regression testing.

## Design Decisions

Verible will be used for SystemVerilog parsing instead of developing a custom parser.

Python and anytree will be used for syntax-tree analysis.

DFT rules will be implemented according to formally defined and approved specifications.

## Limitations

The current investigation establishes the main architectural components but does not constitute a complete audit of the reference implementation.

Formal DFT rule specifications and mentor approval are pending.

## Attribution and AI Assistance

SVALint is used as an architectural reference.

The reference repository was not modified during this investigation.

AI assistance was used to explain framework concepts, guide source-code exploration and prepare documentation.
