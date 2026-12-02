import sys
import os 
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from harmonic_core.trit import TritValue

def run_tests():
    print("--- Testing Module 1: TritValue ---")

    t_over = TritValue(500)
    t_under = TritValue(-999)
    t_free = TritValue(0)
    assert t_over.value == 256 and t_over.is_extreme
    assert t_under.value == -256 and t_under.is_extreme
    assert t_free.is_free
    print("1. Clamping & States:", t_over, "|", t_under, "|", t_free)

    pos = TritValue(150)
    neg = TritValue(-150)
    annihilated = pos.interfere(neg)
    assert annihilated.is_free
    print("2. Opposite Polarity (+150 vs -150):", annihilated.state_label())

    reinforced = TritValue(140).interfere(TritValue(100))
    assert reinforced.value == 190
    print("3. Same Polarity (+140 + +100):", reinforced.state_label())

    normal_push = t_free.mutate_free_state(150)
    extreme_push = t_free.mutate_free_state(-240)
    assert normal_push.is_free
    assert extreme_push.value == -120
    print("4. Free State Mutation (Normal vs Extreme):", normal_push, "->", extreme_push)

    print("\n All TritValue tests passed!")

if __name__ == "__main__":
    run_tests()
