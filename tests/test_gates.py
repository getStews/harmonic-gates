import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from harmonic_core.vm import ResonantVM


PROGRAM = """
; ==========================================
; 1. LOOPS, CMP, INC/DEC & INDEXED MEMORY
; ==========================================
LOAD R1, 0          ; Loop counter (0 -> 4)
LOAD R2, 10         ; Accumulator

loop_start:
    CMP R1, 4       ; Compare R1 against 4
    JMP_FREE loop_end
    MEM_SET R1, R2  ; Store R2 at memory[R1]
    INC R2, 15      ; R2 += 15
    INC R1          ; R1 += 1
    JMP loop_start

loop_end:
    DEC R1          ; R1 = 3 (last written index)
    MEM_GET R6, R1  ; Load memory[3] (should be 10 + 15*3 = 55)
    OUT R6, "Indexed Memory[3] Value"

; ==========================================
; 2. STRING WAVE SEQUENCE LOADING (W_STR)
; ==========================================
W_STR "OPEN"
SEQ_TRAIN "PASSCODE"

W_STR "OPEN"
SEQ_RES R4, "PASSCODE"
OUT R4, "String 'OPEN' Match Score"
W_CLR

W_STR "NOPE"
SEQ_RES R5, "PASSCODE"
OUT R5, "String 'NOPE' Match Score"
W_CLR

; ==========================================
; 3. ASSOCIATIVE PATTERN CLASSIFIER
; ==========================================
TRAIN "DOG", "4_legs", 220
TRAIN "DOG", "furry_tail", 180
TRAIN "DOG", "barks", 256
TRAIN "DOG", "meows", -256
TRAIN "DOG", "climbs_trees", -180

TRAIN "CAT", "4_legs", 220
TRAIN "CAT", "furry_tail", 210
TRAIN "CAT", "barks", -256
TRAIN "CAT", "meows", 256
TRAIN "CAT", "climbs_trees", 230

LOAD R1, 200
STIM "4_legs", R1
STIM "furry_tail", 190
STIM "barks", 240
STIM "climbs_trees", -150

CALL classify_animal
OUT R0, "Animal Decision (+ = DOG, - = CAT)"
HALT

classify_animal:
    RES R2, "DOG"
    RES R3, "CAT"
    PUSH R2
    INV R3
    POP R0
    CLD R0, R3
    THR R0, 200
    JMP_EXT extreme_match
    RET

extreme_match:
    OUT R0, "EXTREME CERTAINTY REACHED"
    RET
"""


def run_tests():
    print("--- Testing Complete R-ASM Engine (v1.1) ---")
    vm = ResonantVM()
    vm.run(PROGRAM)

    assert vm.regs["R6"].value == 55
    assert vm.regs["R4"].value == 256
    assert vm.regs["R5"].value < 0
    assert vm.regs["R0"].value == 256
    print("\n✅ All Complete R-ASM v1.1 tests passed!")


if __name__ == "__main__":
    run_tests()
