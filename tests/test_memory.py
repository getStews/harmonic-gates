import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from harmonic_core.memory import WaveCodec, AssociativeFieldMemory


def run_tests():
    print("--- Testing Module 3: WaveCodec & AssociativeFieldMemory ---")

    # 1. WaveCodec Text Round-Trip
    msg = "HARMONIC 256!"
    encoded_waves = WaveCodec.encode_text(msg)
    decoded_msg = WaveCodec.decode_text(encoded_waves)
    assert decoded_msg == msg
    print(f"1. WaveCodec Text: '{msg}' -> {len(encoded_waves)} waves -> '{decoded_msg}'")

    # 2. WaveCodec Signed Number Round-Trip
    for num in [0, 42, -420, 65535]:
        num_wave = WaveCodec.encode_number(num)
        decoded_num = WaveCodec.decode_number(num_wave)
        assert decoded_num == num
    print("2. WaveCodec Numbers (0, 42, -420, 65535): OK")

    # 3. Distributed Associative Pattern Recognition (DOG vs CAT)
    mem = AssociativeFieldMemory()
    mem.bind_pattern("DOG", {"4_legs": 220, "furry_tail": 180, "barks": 256, "meows": -256})
    mem.bind_pattern("CAT", {"4_legs": 220, "furry_tail": 210, "barks": -256, "meows": 256})

    mem.stimulate("4_legs", 200)
    mem.stimulate("furry_tail", 190)
    mem.stimulate("barks", 240)
    res = mem.resonate()
    assert res["DOG"].value == 256 and res["DOG"].value > res["CAT"].value
    print("3. Associative Pattern Resonance:", res)

    # 4. Order-Dependent Sequence Memory (A -> B vs B -> A)
    wave_a = WaveCodec.encode_char("A")
    wave_b = WaveCodec.encode_char("B")
    mem.bind_sequence("CMD_OPEN", [wave_a, wave_b])

    score_ab = mem.evaluate_sequence([wave_a, wave_b])["CMD_OPEN"]
    score_ba = mem.evaluate_sequence([wave_b, wave_a])["CMD_OPEN"]
    assert score_ab.value == 256
    assert score_ba.value < score_ab.value
    print(f"4. Sequence Order Check: A->B = {score_ab} | B->A = {score_ba}")

    print("\n✅ All WaveCodec & AssociativeFieldMemory tests passed!")


if __name__ == "__main__":
    run_tests()
