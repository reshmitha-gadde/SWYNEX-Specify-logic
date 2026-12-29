# Logic Specification

## Truth table

| reset | enable | input_a | input_b | Y |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |

## Boolean equation

`Y = ~reset & enable & input_a & input_b`

## Clock/reset assumptions
- Reset is active-high and has priority over enable and data inputs.
- Reset asserted (`reset=1`) forces Y=0.
- For a later sequential implementation, assume a rising-edge-triggered clock and synchronous reset. The CSV does not include a clock signal, so this is a documented implementation assumption.
- This task's equation defines the output decision from the four listed inputs. A clocked implementation is not claimed or tested here.

## Input constraints
All four inputs are single-bit values (0 or 1). Missing or non-binary values are invalid and must be flagged, not silently replaced.
