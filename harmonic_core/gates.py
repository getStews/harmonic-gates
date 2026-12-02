from typing import List, Dict, Tuple
from harmonic_core.trit import TritValue

class HarmonicGates:
    @staticmethod
    def INV(a: TritValue) -> TritValue:
        return TritValue(-a.value)

    @staticmethod
    def HRM(a: TritValue, b: TritValue) -> TritValue:
        if a.value > 0 and b.value > 0:
            return TritValue(min(a.value, b.value))
        if a.value < 0 and b.value < 0:
            return TritValue(max(a.value, b.value))
        return TritValue(0)

    @staticmethod
    def SRG(a: TritValue, b: TritValue) -> TritValue:
        if abs(a.value) > abs(b.value):
            return TritValue(a.value)
        if abs(a.value) < abs(b.value):
            return TritValue(b.value)
        return TritValue(a.value if a.value == b.value else 0)

    @staticmethod
    def CLD(a: TritValue, b: TritValue) -> TritValue:
        return TritValue(a.value + b.value)

    @staticmethod
    def THR(a: TritValue, cutoff: int = 200) -> TritValue:
        return TritValue(a.value) if abs(a.value) > cutoff else TritValue(0)

    @staticmethod
    def DECAY(a: TritValue, rate: int = 15) -> TritValue:
        if a.is_free or a.is_extreme:
            return TritValue(a.value)
        if a.value > 0:
            return TritValue(max(0, a.value - rate))
        return TritValue(min(0, a.value + rate))

    @staticmethod
    def BIND(target: TritValue, driver: TritValue) -> TritValue:
        if target.is_free:
            return TritValue(driver.value)
        if driver.is_extreme:
            return HarmonicGates.CLD(target, driver)
        return target

    @staticmethod
    def PHASE_SHIFT(wave: List[TritValue], steps: int = 1) -> List[TritValue]:
        if not wave:
            return []
        steps = steps % len(wave)
        return wave[-steps:] + wave[:-steps]

class ResonantCircuits:

    @staticmethod
    def polarity_lock(a: TritValue, b: TritValue) -> Tuple[TritValue, TritValue]:
        net = HarmonicGates.CLD(a, b)
        harmony = HarmonicGates.HRM(a, b)
        return net, harmony

    @staticmethod
    def extreme_decision_latch(sensor_a: TritValue, sensor_b: TritValue, memory_slot: TritValue) -> TritValue:
        consensus = HarmonicGates.HRM(sensor_a, sensor_b)
        extreme_only = HarmonicGates.THR(consensus, cutoff=200)
        return HarmonicGates.BIND(memory_slot, extreme_only)

class HardwareBus:
    def __init__(self):
        self.registers: Dict[str, TritValue] = {f"R{i}": TritValue(0) for i in range(8)}
        self.wave_reg: List[TritValue] = [TritValue(0)] * 4

        self.flags: Dict[str, bool] = {
                "IS_FREE": True,
                "IS_EXTREME": False,
                "IS_POSITIVE": False,
                "IS_NEGATIVE": False,
                "CONFLICT": False,
            }
 
    def update_flags(self, result: TritValue, conflict_occured: bool = False):
        self.flags["IS_FREE"] = result.is_free
        self.flags["IS_EXTREME"] = result.is_extreme
        self.flags["IS_POSITIVE"] = result.value > 0
        self.flags["IS_NEGATIVE"] = result.value < 0
        self.flags["CONFLICT"] = conflict_occured

    def clock_tick(self, decay_rate: int = 15):
        for reg_name in self.registers:
            self.registers[reg_name] = HarmonicGates.DECAY(self.registers[reg_name], decay_rate)
        self.wave_reg = [HarmonicGates.DECAY(t, decay_rate) for t in self.wave_reg]

