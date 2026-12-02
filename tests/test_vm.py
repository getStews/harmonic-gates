import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from harmonic_core.vm import ResonantVM


PROGRAM = """
; ==========================================
; PART 1: ASSOCIATIVE PATTERN CLASSIFIER
; ==========================================
TRAIN "DOG", "4_legs", 220
TRAIN "DOG", "furry_tail", 180
TRAIN "DOG", "barks", 256
TRAIN "DOG", "meows", -256
TRAIN "DOG", "climbs_trees", -180

TRAIN "CAT", "climbs_trees", 230
TRAIN "CAT", "4_legs", 220
TRAIN "CAT", "furry_tail", 210
TRAIN "CAT", "barks", -256
TRAIN "CAT", "meows", 256

LOAD R1, 200
STIM "4_legs", R1
STIM "furry_tail", 190
STIM "barks", 240
STIM "climbs_trees", -150

CALL classify_animal
OUT R0, "Animal Decision (+ = DOG, - = CAT)"

; ==========================================
; PART 2: TEMPORAL SEQUENCE RECOGNITION
; ==========================================
; Train sequence "UNLOCK" as A -> B
W_ENC "A"
W_PUSH
W_ENC "B"
W_PUSH
SEQ_TRAIN "UNLOCK"

; Test forward sequence A -> B (Stored in R4)
W_ENC "A"
W_PUSH
W_ENC "B"
W_PUSH
SEQ_RES R4, "UNLOCK"
OUT R4, "Sequence A -> B Score"
W_CLR

; Test reverse sequence B -> A (Stored in R5)
W_ENC "B"
W_PUSH
W_ENC "A"
W_PUSH
SEQ_RES R5, "UNLOCK"
OUT R5, "Sequence B -> A Score"
W_CLR

HALT

; --- Subroutine: classify_animal ---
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
    print("--- Testing Module 4: ResonantVM (R-ASM Engine) ---")
    vm = ResonantVM()
    vm.run(PROGRAM)

    assert vm.regs["R0"].value == 256
    assert vm.regs["R4"].value == 256
    assert vm.regs["R5"].value < vm.regs["R4"].value
    print("\n✅ All ResonantVM & R-ASM tests passed!")


if __name__ == "__main__":
    run_tests()
