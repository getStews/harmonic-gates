# Harmonic Gates (Harmonic Binary Architecture)

**I make this system as our binary system are going to hit their limits, I dont say it can replace or not replace it but I try its as an experiemental project. Hope You Like It. It writen in python for test if people like it I try to make it on hardware level.**

# What I Make And What Exist
- Harmonic Logic Gates [x] this thing is purely mine and i make it on a random day when try to change in logic gates on paper. I name it as it pretty much behave like waves and Note: I choose -256 and +256 not a hard limit but it a good choose for power to performance.

- Other things like 'Resonance Memory', 'Trit Structure', and 'Anolog system' like concept pretty much live before but in binery system.

# Ai Summary:

# Harmonic Gates (Harmonic Binary Architecture)

**Harmonic Gates** is an experimental, non-binary computing simulation framework written in Python. Instead of rigid `0` and `1` binary switches and fixed memory addresses, it computes over a continuous **-256 to +256 Balanced Fuzzy-Trit spectrum** using wave interference, temporal clock decay, phase-shifted sequence memory, and distributed associative fields.

---

## Core Architecture

### 1. The `-256` to `+256` Balanced Fuzzy-Trit Spectrum (`TritValue`)
Traditional binary forces every signal into `0` (OFF) or `1` (ON). Harmonic Gates models signals as continuous wave amplitudes clamped between `-256` and `+256`:

| Range | State | Meaning |
| :--- | :--- | :--- |
| **`-256` to `-201`** | `EXTREME FALSE` | Latched inhibition; resists temporal clock decay and overrides active states. |
| **`-200` to `-1`** | `FALSE` | Graded degrees of inhibition / opposition. |
| **`0`** | `FREE` | Uncommitted / superposition state; yields to incoming context. |
| **`+1` to `+200`** | `TRUE` | Graded degrees of activation / truth. |
| **`+201` to `+256`** | `EXTREME TRUE` | Latched certainty; resists temporal clock decay and overrides active states. |

**Exclusive Polarity Rule:** Opposing polarities cannot coexist in the same channel—they interfere and collapse into a single net vector (`+150` colliding with `-150` annihilates to `0:FREE`).

---

### 2. Harmonic Logic Gates (`HarmonicGates`)
Replaces Boolean `AND`, `OR`, and `NOT` with wave-based operations:

| Gate | Name | Behavior |
| :--- | :--- | :--- |
| **`INV(a)`** | Invert | Flips wave polarity (`+200` \(\rightarrow\) `-200`). `0` remains `0`. |
| **`HRM(a, b)`** | Harmony | Replaces `AND`. Returns weakest shared magnitude if polarities match; else `0`. |
| **`SRG(a, b)`** | Surge | Replaces `OR`. Stronger magnitude dominates; equal opposites annihilate to `0`. |
| **`CLD(a, b)`** | Collide | Wave addition enforcing Exclusive Polarity, clamped to `[-256, +256]`. |
| **`THR(a, cutoff)`** | Threshold | Collapses non-extreme signals (`|val| <= cutoff`) back to `0` (`FREE`). |
| **`DECAY(a, rate)`** | Clock Relaxation | Weak signals fade toward `0` every clock tick; extreme states (`> ±200`) stay latched. |
| **`BIND(target, driver)`** | Free-State Modulator | Populates `0` (`FREE`) slots directly; protects active slots unless `driver` is Extreme (`> ±200`). |
| **`PHASE_SHIFT(wave, steps)`** | Sequence Gate | Rotates a 4-channel wave frame to encode temporal order (`A -> B` vs `B -> A`). |

---

### 3. WaveCodec & Associative Field Memory (`memory.py`)
* **`WaveCodec`:** Replaces ASCII and binary integers with 4-channel trigonometric/phase wave signatures in `[-256, +256]` and arbitrary-length signed base-256 integer waves (no 32-bit/64-bit integer overflow).
* **`AssociativeFieldMemory`:** Concepts do not live at fixed RAM addresses. Instead, concepts emerge dynamically from shared feature excitation and phase-shifted sequence matching.

---

### 4. R-ASM Virtual Machine (`ResonantVM`)
A two-pass assembler and stack-based virtual CPU with 8 scalar registers (`R0`–`R7`), a 4-channel wave register (`W0`), resonance status flags (`FREE`, `EXT`, `POS`, `NEG`), and native opcodes for gates, associative training, and sequence recognition.

---

## Project Structure

```text
harmonic-gates/
├── harmonic_core/
│   ├── __init__.py       # Package exports
│   ├── trit.py           # TritValue (-256 to +256 spectrum & interference)
│   ├── gates.py          # HarmonicGates, ResonantCircuits & HardwareBus
│   ├── memory.py         # WaveCodec & AssociativeFieldMemory
│   └── vm.py             # ResonantVM & Two-Pass R-ASM Assembler
├── tests/
│   ├── test_trit.py      # Unit tests for TritValue
│   ├── test_gates.py     # Unit tests for Gates, Decay & HardwareBus
│   ├── test_memory.py    # Unit tests for WaveCodec & Associative Memory
│   └── test_vm.py        # End-to-end R-ASM Virtual Machine test
├── LICENSE               # MIT License
└── README.md
```

---

## Quickstart

Requires **Python 3.10+** (zero external dependencies—built purely on the Python standard library).

```bash
git clone https://github.com/getStews/harmonic-gates.git
cd harmonic-gates

# Run the test suite
python tests/test_trit.py
python tests/test_gates.py
python tests/test_memory.py
python tests/test_vm.py
```

### Example: R-ASM Pattern & Sequence Program

```python
from harmonic_core import ResonantVM

program = """
; Train distributed features in the associative field
TRAIN "DOG", "4_legs", 220
TRAIN "DOG", "barks", 256
TRAIN "CAT", "4_legs", 220
TRAIN "CAT", "barks", -256

; Stimulate sensory inputs
STIM "4_legs", 200
STIM "barks", 240

; Resonate and collide competing concepts
RES R0, "DOG"
RES R1, "CAT"
INV R1
CLD R0, R1
OUT R0, "Net Decision (+ = DOG, - = CAT)"
HALT
"""

vm = ResonantVM()
vm.run(program)
```

---

## Roadmap

- [x] **v1.0:** Balanced Fuzzy-Trit core (`-256` to `+256`), Harmonic Logic Gates, Temporal Decay, `WaveCodec`, Associative Sequence Memory, and `ResonantVM` (`R-ASM`).
- [ ] **v1.1:** Interactive `R-ASM` REPL & visual wave inspector.
- [ ] **v2.0:** High-level C-like resonant programming language (`trit`, `pattern`, `when_harmony`, `when_extreme`) compiling directly to `R-ASM`.

---

## License

Released under the **MIT License**. See `LICENSE` for details.
