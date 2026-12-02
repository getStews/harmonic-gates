import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from harmonic_core.trit import TritValue
from harmonic_core.gates import HarmonicGates, ResonantCircuits, HardwareBus


def run_tests():
    print("--- Testing Module 2: HarmonicGates & HardwareBus ---")

    # 1. Core Harmonic Gates
    s_true = TritValue(220)
    w_true = TritValue(90)
    s_false = TritValue(-220)

    assert HarmonicGates.INV(s_true).value == -220
    assert HarmonicGates.HRM(s_true, w_true).value == 90
    assert HarmonicGates.HRM(s_true, s_false).is_free
    assert HarmonicGates.SRG(w_true, s_false).value == -220
    assert HarmonicGates.CLD(s_true, s_false).is_free
    assert HarmonicGates.THR(w_true).is_free
    assert HarmonicGates.THR(s_true).value == 220
    print("1. Core Gates (INV, HRM, SRG, CLD, THR): OK")

    # 2. Temporal Decay & Latching
    bus = HardwareBus()
    bus.registers["R1"] = TritValue(50)     # Unlatched weak signal
    bus.registers["R2"] = TritValue(-230)   # Extreme latched signal
    bus.clock_tick(decay_rate=30)
    assert bus.registers["R1"].value == 20
    assert bus.registers["R2"].value == -230
    bus.clock_tick(decay_rate=30)
    assert bus.registers["R1"].is_free      # Faded completely to 0
    assert bus.registers["R2"].value == -230 # Still latched!
    print("2. Temporal Decay & Extreme Latching: OK")

    # 3. Free-State Write Protection (BIND)
    slot = TritValue(0)
    slot = HarmonicGates.BIND(slot, TritValue(120))  # Free state accepts +120
    assert slot.value == 120
    slot = HarmonicGates.BIND(slot, TritValue(-90))  # Weak -90 blocked
    assert slot.value == 120
    slot = HarmonicGates.BIND(slot, TritValue(-240)) # Extreme -240 overrides
    assert slot.value == -120
    print("3. Free-State BIND Protection & Override: OK")

    # 4. Sequence Phase Shifting
    seq = [TritValue(200), TritValue(-100), TritValue(0), TritValue(50)]
    shifted = HarmonicGates.PHASE_SHIFT(seq, steps=1)
    assert shifted == [TritValue(50), TritValue(200), TritValue(-100), TritValue(0)]
    print("4. Sequence Phase Shift:", shifted)

    # 5. Compound Decision Latch
    latched = ResonantCircuits.extreme_decision_latch(TritValue(210), TritValue(240), TritValue(0))
    assert latched.value == 210
    print("5. Extreme Decision Latch:", latched)

    print("\n✅ All HarmonicGates & HardwareBus tests passed!")


if __name__ == "__main__":
    run_tests()
