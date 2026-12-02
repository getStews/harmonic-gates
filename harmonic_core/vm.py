import re
from typing import Dict, List, Tuple
from harmonic_core.trit import TritValue
from harmonic_core.gates import HarmonicGates
from harmonic_core.memory import WaveCodec, AssociativeFieldMemory


class ResonantVM:
    """
    Virtual Machine & Two-Pass Assembler for R-ASM (-256 to +256 Architecture).
    Unifies Scalar Registers (R0-R7), Wave Register (W0), Indexed Scratchpad Memory,
    Call/Data Stacks, Associative Pattern Memory, and Sequence Memory.
    """

    def __init__(self, mem_size: int = 256):
        self.regs: Dict[str, TritValue] = {f"R{i}": TritValue(0) for i in range(8)}
        self.w0: List[TritValue] = [TritValue(0)] * 4
        self.wave_stream: List[List[TritValue]] = []
        self.memory: List[TritValue] = [TritValue(0)] * mem_size

        self.field = AssociativeFieldMemory()
        self.data_stack: List[TritValue] = []
        self.call_stack: List[int] = []

        self.flags: Dict[str, bool] = {
            "FREE": True,
            "EXT": False,
            "POS": False,
            "NEG": False,
        }
        self.pc = 0
        self.running = False

    def _update_flags(self, val: TritValue):
        self.flags["FREE"] = val.is_free
        self.flags["EXT"] = val.is_extreme
        self.flags["POS"] = val.value > 0
        self.flags["NEG"] = val.value < 0

    def _resolve_operand(self, token: str) -> TritValue:
        token = token.strip()
        if token in self.regs:
            return self.regs[token]
        return TritValue(int(token))

    def _resolve_index(self, token: str) -> int:
        token = token.strip()
        idx = self.regs[token].value if token in self.regs else int(token)
        if idx < 0 or idx >= len(self.memory):
            raise IndexError(f"Memory address out of bounds: {idx}")
        return idx

    def _tokenize(self, line: str) -> Tuple[str, List[str]]:
        line = line.split(";")[0].strip()
        if not line:
            return "", []
        parts = line.split(None, 1)
        opcode = parts[0].upper()
        if len(parts) == 1:
            return opcode, []
        args = [
            arg.strip().strip('"').strip("'")
            for arg in re.split(r',(?=(?:[^"]*"[^"]*")*[^"]*$)', parts[1])
        ]
        return opcode, args

    def assemble(self, source_code: str) -> Tuple[List[Tuple[str, List[str]]], Dict[str, int]]:
        """Pass 1: Extract labels and clean instructions."""
        instructions: List[Tuple[str, List[str]]] = []
        labels: Dict[str, int] = {}
        for raw_line in source_code.splitlines():
            clean = raw_line.split(";")[0].strip()
            if not clean:
                continue
            if clean.endswith(":"):
                label_name = clean[:-1].strip()
                labels[label_name] = len(instructions)
            else:
                op, args = self._tokenize(clean)
                if op:
                    instructions.append((op, args))
        return instructions, labels

    def run(self, source_code: str, max_cycles: int = 5000):
        instructions, labels = self.assemble(source_code)
        self.pc = 0
        self.running = True
        cycles = 0

        while self.running and self.pc < len(instructions):
            if cycles >= max_cycles:
                raise RuntimeError("CPU Halted: Max cycle limit reached.")
            cycles += 1

            op, args = instructions[self.pc]
            self.pc += 1

            # --- DATA & FREE-STATE OPS ---
            if op == "LOAD":
                val = self._resolve_operand(args[1])
                self.regs[args[0]] = val
                self._update_flags(val)

            elif op == "MOV":
                val = TritValue(self.regs[args[1]].value)
                self.regs[args[0]] = val
                self._update_flags(val)

            elif op == "BIND":
                res = HarmonicGates.BIND(self.regs[args[0]], self._resolve_operand(args[1]))
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "FREE":
                self.regs[args[0]] = TritValue(0)
                self._update_flags(self.regs[args[0]])

            # --- ARITHMETIC, COMPARISON & COUNTERS ---
            elif op == "CMP":
                # Non-destructive comparison: updates flags based on (R1 - operand)
                a = self.regs[args[0]].value
                b = self._resolve_operand(args[1]).value
                self._update_flags(TritValue(a - b))

            elif op == "INC":
                step = int(args[1]) if len(args) > 1 else 1
                res = TritValue(self.regs[args[0]].value + step)
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "DEC":
                step = int(args[1]) if len(args) > 1 else 1
                res = TritValue(self.regs[args[0]].value - step)
                self.regs[args[0]] = res
                self._update_flags(res)

            # --- INDEXED SCRATCHPAD MEMORY ---
            elif op == "MEM_SET":
                # MEM_SET idx_or_reg, val_or_reg
                idx = self._resolve_index(args[0])
                val = self._resolve_operand(args[1])
                self.memory[idx] = TritValue(val.value)
                self._update_flags(val)

            elif op == "MEM_GET":
                # MEM_GET R1, idx_or_reg
                idx = self._resolve_index(args[1])
                val = TritValue(self.memory[idx].value)
                self.regs[args[0]] = val
                self._update_flags(val)

            # --- HARMONIC GATES ---
            elif op == "HRM":
                res = HarmonicGates.HRM(self.regs[args[0]], self._resolve_operand(args[1]))
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "SRG":
                res = HarmonicGates.SRG(self.regs[args[0]], self._resolve_operand(args[1]))
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "CLD":
                res = HarmonicGates.CLD(self.regs[args[0]], self._resolve_operand(args[1]))
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "INV":
                res = HarmonicGates.INV(self.regs[args[0]])
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "THR":
                cutoff = int(args[1]) if len(args) > 1 else 200
                res = HarmonicGates.THR(self.regs[args[0]], cutoff)
                self.regs[args[0]] = res
                self._update_flags(res)

            # --- ASSOCIATIVE PATTERN MEMORY ---
            elif op == "TRAIN":
                self.field.train(args[0], args[1], int(args[2]))

            elif op == "STIM":
                sig = self._resolve_operand(args[1])
                self.field.stimulate(args[0], sig)

            elif op == "RES":
                res = self.field.resonate_concept(args[1])
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "CLR_FIELD":
                self.field.clear_field()

            # --- WAVECODEC & SEQUENCE MEMORY ---
            elif op == "W_ENC":
                self.w0 = WaveCodec.encode_char(args[0])

            elif op == "W_STR":
                # Encodes an entire string into wave_stream in one instruction
                self.wave_stream.extend(WaveCodec.encode_text(args[0]))

            elif op == "W_SHF":
                steps = int(args[0]) if args else 1
                self.w0 = HarmonicGates.PHASE_SHIFT(self.w0, steps)

            elif op == "W_PUSH":
                self.wave_stream.append([TritValue(t.value) for t in self.w0])

            elif op == "W_CLR":
                self.wave_stream.clear()

            elif op == "SEQ_TRAIN":
                self.field.bind_sequence(args[0], self.wave_stream)
                self.wave_stream.clear()

            elif op == "SEQ_RES":
                scores = self.field.evaluate_sequence(self.wave_stream)
                res = scores.get(args[1], TritValue(0))
                self.regs[args[0]] = res
                self._update_flags(res)

            elif op == "W_OUT":
                decoded = WaveCodec.decode_wave(self.w0)
                print(f"[WAVE] W0={self.w0} -> '{decoded}'")

            # --- STACK & FUNCTIONS ---
            elif op == "PUSH":
                self.data_stack.append(TritValue(self.regs[args[0]].value))

            elif op == "POP":
                if not self.data_stack:
                    raise RuntimeError("Stack Underflow")
                val = self.data_stack.pop()
                self.regs[args[0]] = val
                self._update_flags(val)

            elif op == "CALL":
                self.call_stack.append(self.pc)
                self.pc = labels[args[0]]

            elif op == "RET":
                if not self.call_stack:
                    self.running = False
                else:
                    self.pc = self.call_stack.pop()

            # --- CONTROL FLOW ---
            elif op == "JMP":
                self.pc = labels[args[0]]
            elif op == "JMP_POS":
                if self.flags["POS"]:
                    self.pc = labels[args[0]]
            elif op == "JMP_NEG":
                if self.flags["NEG"]:
                    self.pc = labels[args[0]]
            elif op == "JMP_FREE":
                if self.flags["FREE"]:
                    self.pc = labels[args[0]]
            elif op == "JMP_EXT":
                if self.flags["EXT"]:
                    self.pc = labels[args[0]]

            # --- CLOCK & IO ---
            elif op == "TICK":
                rate = int(args[0]) if args else 15
                for r in self.regs:
                    self.regs[r] = HarmonicGates.DECAY(self.regs[r], rate)
                self.w0 = [HarmonicGates.DECAY(t, rate) for t in self.w0]

            elif op == "OUT":
                label = args[1] if len(args) > 1 else args[0]
                print(f"[OUT] {label}: {self.regs[args[0]]}")

            elif op == "HALT":
                self.running = False

            else:
                raise SyntaxError(f"Unknown R-ASM instruction: {op}")
