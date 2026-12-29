# SWYNEX VLSI Design Internship — Task 1: Specify Logic

## Project
Digital Controller (simulated). This is a fictional practice exercise, not a real client project.

## Files
- `practice_input_with_observed.csv` — supplied practice records with calculated observed output and comparison.
- `truth_table.csv` — truth table for all 16 combinations in the supplied data.
- `validation_results.csv` — three documented validation scenarios.
- `logic_specification.md` — Boolean equation, assumptions, and limitations.
- `validate_logic.py` — reproducible checker for the supplied practice records.

## Logic
The output is asserted only when reset is inactive, enable is asserted, and both data inputs are 1:

`Y = NOT(reset) AND enable AND input_a AND input_b`

## Assumptions
1. `reset` is active-high: 1 means reset is asserted and forces output low.
2. `enable`, `input_a`, and `input_b` are single-bit binary inputs (0 or 1).
3. For the sequential implementation in a later task, assume a rising-edge-triggered clock and synchronous active-high reset. The supplied CSV has no clock column, so clocked behavior is an explicit design assumption, not something proven by this dataset.
4. Missing or non-binary inputs are invalid and must be flagged; they are not silently converted to zero.
5. The current task specifies the combinational decision equation. The exact registered-output behavior will be implemented and verified in later tasks if required.

## Validation
All 16 supplied practice rows are evaluated using the equation and compared with `expected_output`. The separate validation file includes:
- a normal valid case,
- a missing-input case,
- a non-binary constraint-violation case.

The latter two are clearly labeled synthetic validation cases.

## Reproduction
Run:
```bash
python validate_logic.py
```
Requires Python 3 and pandas. The script prints each supplied case and whether the calculated output matches the supplied expected output.

## Limitations
The practice dataset contains no clock waveform, timing constraints, reset-release timing, or physical hardware measurements. Therefore, no timing, synthesis, FPGA-board, or hardware claims are made in Task 1.
