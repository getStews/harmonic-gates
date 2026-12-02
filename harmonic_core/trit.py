class TritValue:
    MIN_VAL = -256
    MAX_VAL = 256
    EXTREME_THRESHOLD = 200

    def __init__(self, value: int = 0):
        self.value = max(self.MIN_VAL, min(self.MAX_VAL, int(value)))

    @property
    def is_free(self) -> bool:
        return self.value == 0

    @property
    def is_extreme(self) -> bool:
        return abs(self.value) > self.EXTREME_THRESHOLD

    def interfere(self, other: "TritValue") -> "TritValue":
        if self.is_free:
            return TritValue(other.value)
        if other.is_free:
            return TritValue(self.value)

        # Same polarity reinforce
        if (self.value > 0 and other.value > 0) or (self.value < 0 and other.value < 0):
            return TritValue(self.value + (other.value // 2))

        # Opposite polarity cancels out
        return TritValue(self.value + other.value)

    def mutate_free_state(self, context_force: int) -> "TritValue":
        if self.is_free and abs(context_force) > self.EXTREME_THRESHOLD:
            return TritValue(context_force // 2)
        return self

    def state_label(self) -> str: 
        if self.is_free:
            return "FREE/UNKNOWN (0)"
        if self.value > self.EXTREME_THRESHOLD:
            return f"EXTREME TRUE (+{self.value})"
        if self.value > 0:
            return f"TRUE (+{self.value})"
        if self.value < -self.EXTREME_THRESHOLD:
            return f"EXTREME FALSE (+{self.value})"
        return f"FALSE (+{self.value})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, TritValue):
            return self.value == other.value
        return False

    def __repr__(self) -> str:
        if self.is_free:
            return "Trit(0:FREE)"
        tag = "EXT" if self.is_extreme else "STD"
        return f"Trit({self.value:+d}:{tag})"

