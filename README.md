# Design of an Integrated Circuit (IC) for Comparison of Two 2-bit Binary Numbers

A fully transistor-level **2-bit magnitude comparator** implemented in **180 nm CMOS**. The design combines **Static CMOS** and **Complex CMOS** logic families to get low static power, high switching speed, glitch-free outputs and a compact transistor count.

- **Transistors:** 56 (L = 180 nm, W = 400 nm)
- **Supply voltage:** 1.8 V
- **Schematic and simulation:** LTspice (PTM Level 49 MOSFET models)
- **Layout:** Microwind

## Functional requirements

- Compare two 2-bit unsigned inputs `A = A1A0` and `B = B1B0`.
- Produce three one-hot outputs: `A > B`, `A = B`, `A < B`. Exactly one is HIGH for any valid input.
- Outputs must be glitch-free and stable. No two outputs may be HIGH at the same time.
- Use at least two logic families (Static, Complex, Dynamic). This design uses **Static + Complex CMOS**.

## Working principle

The comparison is hierarchical, like comparing two-digit decimal numbers:

1. Compare the MSBs (`A1` vs `B1`). If they differ, the result is decided.
2. If the MSBs are equal, compare the LSBs (`A0` vs `B0`).

With two 2-bit inputs there are 2^2 x 2^2 = 16 input combinations, all of which the circuit resolves.

## Logic expressions

```
A = B :  (A1 XNOR B1) . (A0 XNOR B0)
A > B :  A1.B1' + (A1 XNOR B1) . A0.B0'
A < B :  A1'.B1 + (A1 XNOR B1) . A0'.B0
```

Mutual exclusivity: `(A>B) + (A=B) + (A<B) = 1`, and every pairwise product of the three outputs is 0.
Run `python verify_truth_table.py` to check the expressions against the truth table in `truth_table.csv`.

## Truth table

| A1 | A0 | B1 | B0 | A > B | A < B | A = B |
|----|----|----|----|:-----:|:-----:|:-----:|
| 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 0 | 0 | 1 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 1 |

## Circuit design

- **Static CMOS:** input buffer inverters and intermediate XNOR cells (simple, zero static power).
- **Complex CMOS:** the three output stages, each implementing compound 2-bit comparison logic in a single transistor stage. This reduces propagation delay and transistor count compared to a cascaded gate-level design.

## Results

- **LTspice:** a 5 ns transient simulation at 1.8 V drives all 16 input combinations. The three outputs respond correctly with full rail-to-rail swing.
- **Microwind:** the physical layout uses four metal layers, and all three comparison outputs are labelled.

## Repository structure

| Path | Contents |
|------|----------|
| `docs/` | Project report (PDF) |
| `ltspice/` | LTspice schematic (`.asc`) and simulation files |
| `microwind/` | Microwind layout (`.MSK`) files |
| `images/` | Schematic, layout and waveform figures |
| `truth_table.csv` | Truth table in CSV form |
| `verify_truth_table.py` | Checks the Boolean expressions against the truth table |

## Team

| Matric ID | Name | Contribution |
|-----------|------|--------------|
| ET231002 | Neaz Tamzid Nishan | Partial logic design, partial LTspice schematic, report writing |
| ET231003 | Mohammad Sultan Shah Saimon | Partial logic design, Boolean derivation, truth table, LTspice schematic, Microwind layout |
| ET231004 | Mohamad Nafiz Hossain | Partial logic design, partial LTspice schematic, partial Microwind layout, report writing |
