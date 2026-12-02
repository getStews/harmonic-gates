import sys
from harmonic_core.vm import ResonantVM
from harmonic_core.memory import WaveCodec


BANNER = """
============================================================
  HARMONIC GATES — R-ASM Interactive Virtual Machine (v1.2)
  Balanced Fuzzy-Trit Spectrum [-256 to +256]
============================================================
Type any R-ASM instruction (e.g. LOAD R0, 150 | CLD R0, -200)
REPL Commands:
  REGS   -> Show scalar registers (R0-R7), W0 wave & flags
  FIELD  -> Show active associative field & trained concepts
  RESET  -> Reset VM registers, memory, and associative field
  HELP   -> Show quick R-ASM opcode reference
  EXIT   -> Quit REPL
============================================================
"""

HELP_TEXT = """
--- Quick R-ASM Opcode Reference ---
Data:      LOAD R1, 150 | MOV R1, R2 | BIND R1, R2 | FREE R1
Math/Mem:  CMP R1, R2 | INC R1 | DEC R1 | MEM_SET 0, R1 | MEM_GET R1, 0
Gates:     HRM R1, R2 | SRG R1, R2 | CLD R1, R2 | INV R1 | THR R1, 200
Memory:    TRAIN "DOG", "barks", 256 | STIM "barks", 200 | RES R0, "DOG"
Waves:     W_ENC "A" | W_STR "OPEN" | W_SHF 1 | SEQ_TRAIN "KEY" | SEQ_RES R0, "KEY"
System:    TICK 15 | OUT R0, "Label" | W_OUT
"""


def print_state(vm: ResonantVM):
    reg_str = " | ".join(f"{k}: {v}" for k, v in vm.regs.items())
    active_flags = [k for k, v in vm.flags.items() if v]
    decoded_w0 = WaveCodec.decode_wave(vm.w0)
    print(f"\n[REGS]  {reg_str}")
    print(f"[WAVE]  W0={vm.w0} ('{decoded_w0}') | Stream Frames: {len(vm.wave_stream)}")
    print(f"[FLAGS] {', '.join(active_flags) if active_flags else 'NONE'}\n")


def print_field(vm: ResonantVM):
    print("\n--- Associative Field Memory ---")
    print("Active Excitations:", vm.field.active_field or "{}")
    print("Current Resonance: ", vm.field.resonate() or "{}")
    print("Trained Sequences: ", list(vm.field.sequence_web.keys()) or "[]")
    print()


def start_repl():
    vm = ResonantVM()
    print(BANNER)

    while True:
        try:
            raw = input("rasm> ").strip()
            if not raw:
                continue

            cmd = raw.upper()
            if cmd in ("EXIT", "QUIT"):
                print("Halting ResonantVM. Goodbye!")
                break
            elif cmd == "REGS":
                print_state(vm)
            elif cmd == "FIELD":
                print_field(vm)
            elif cmd == "RESET":
                vm = ResonantVM()
                print("[SYSTEM] VM state reset to 0:FREE.\n")
            elif cmd == "HELP":
                print(HELP_TEXT)
            else:
                vm.execute_line(raw)
                # Auto-display R0 or affected register summary after instruction
                active_flags = [k for k, v in vm.flags.items() if v]
                print(f"  -> Flags: [{', '.join(active_flags)}]")

        except KeyboardInterrupt:
            print("\nUse EXIT to quit.")
        except Exception as e:
            print(f"[ERROR] {e}")


def run_file(filepath: str):
    vm = ResonantVM()
    with open(filepath, "r", encoding="utf-8") as f:
        code = f.read()
    vm.run(code)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_file(sys.argv[1])
    else:
        start_repl()
