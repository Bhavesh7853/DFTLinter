# Verible CST Exploration

## Objective

Understand how SystemVerilog source code can be converted into a searchable syntax tree using Verible, JSON, Python and anytree.

## Experimental Files

| File | Purpose |
|---|---|
| sample.sv | Positive-edge-triggered D flip-flop |
| sample.json | Verible-generated concrete syntax tree |
| explore_cst.py | Recursive JSON-to-anytree conversion |
| tree_output.txt | Recorded experimental output |

## Methodology

1. Create a SystemVerilog module.
2. Validate its syntax using Verible.
3. Export its concrete syntax tree in JSON format.
4. Load the JSON using Python.
5. Recursively convert JSON objects into anytree nodes.
6. Traverse the tree to identify hardware constructs.
7. Extract clock-edge tokens and source line numbers.

## Reproduction

Run the following commands from the DFTLinter project root:

```bash
verible-verilog-syntax experiments/cst/sample.sv
verible-verilog-syntax --printtree --export_json experiments/cst/sample.sv > experiments/cst/sample.json
python -m json.tool experiments/cst/sample.json > /dev/null
python experiments/cst/explore_cst.py
```

## Observed Results

| Parameter | Result |
|---|---:|
| SystemVerilog source lines | 9 |
| JSON output lines | 436 |
| anytree nodes | 78 |
| Module declarations | 1 |
| Port declarations | 3 |
| Always statements | 1 |
| Event expressions | 1 |
| Nonblocking assignments | 1 |
| Detected edge | posedge |
| Detected source line | 6 |

## Conclusion

The experiment successfully demonstrates SystemVerilog syntax analysis using Verible and Python.

The generated syntax tree can be traversed to identify hardware constructs and retrieve source locations without implementing a custom SystemVerilog parser.

## Limitations

The experiment currently supports a single sample file. Optional null children are skipped, and comprehensive error handling is not implemented.

Clock-edge token detection does not yet distinguish clocks from asynchronous control signals.

This is a preliminary learning experiment, not a completed DFT rule or production parser integration.

## References

- https://github.com/chipsalliance/verible
- https://github.com/AsFigo/svalint
- https://anytree.readthedocs.io/

## AI Assistance

AI assistance was used to guide the experiment, draft the Python example and prepare documentation. The experimental commands were executed locally, and the observed results were verified against terminal output.
