import math
from typing import Dict, List
from harmonic_core.trit import TritValue
from harmonic_core.gates import HarmonicGates


class WaveCodec:
    """
    Custom Number and Alphabet Encoding System.
    Replaces ASCII/binary with 4-channel resonant wave sequences in [-256, +256].
    """
    CHARSET = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,!?"

    @classmethod
    def encode_char(cls, char: str) -> List[TritValue]:
        char = char.upper()
        idx = cls.CHARSET.find(char)
        if idx == -1:
            return [TritValue(0)] * 4  # Unknown character stays in Free State

        t1 = int(math.sin(idx + 1) * 256)
        t2 = int(math.cos(idx + 1) * 256)
        t3 = ((idx * 13) % 513) - 256
        t4 = -t1 if idx % 2 == 0 else t2
        return [TritValue(t1), TritValue(t2), TritValue(t3), TritValue(t4)]

    @classmethod
    def encode_wave_raw(cls, char: str) -> List[int]:
        return [t.value for t in cls.encode_char(char)]

    @classmethod
    def decode_wave(cls, wave: List[TritValue]) -> str:
        best_char = "?"
        lowest_diff = float("inf")
        for ch in cls.CHARSET:
            target = cls.encode_wave_raw(ch)
            diff = sum(abs(a.value - b) for a, b in zip(wave, target))
            if diff < lowest_diff:
                lowest_diff = diff
                best_char = ch
        return best_char if lowest_diff < 150 else "~(FREE)"

    @classmethod
    def encode_text(cls, text: str) -> List[List[TritValue]]:
        return [cls.encode_char(ch) for ch in text]

    @classmethod
    def decode_text(cls, waves: List[List[TritValue]]) -> str:
        return "".join(cls.decode_wave(w) for w in waves)

    @classmethod
    def encode_number(cls, num: int) -> List[TritValue]:
        """Encodes an integer into a signed base-256 wave sequence."""
        if num == 0:
            return [TritValue(0)]
        wave = []
        n = abs(num)
        sign = 1 if num > 0 else -1
        while n > 0:
            rem = n % 256
            wave.append(TritValue(rem * sign))
            n //= 256
        return wave

    @classmethod
    def decode_number(cls, wave: List[TritValue]) -> int:
        """Decodes a signed base-256 wave sequence back into an integer."""
        total = 0
        for power, trit in enumerate(wave):
            total += trit.value * (256 ** power)
        return total


class AssociativeFieldMemory:
    """
    Non-positional, pattern-based & sequence-aware memory.
    Concepts do not occupy fixed addresses; they emerge from shared feature
    resonance and phase-shifted temporal sequences.
    """

    def __init__(self):
        # Maps feature_name -> {concept_name: weight (-256 to +256)}
        self.synaptic_web: Dict[str, Dict[str, int]] = {}
        # Active excitation levels of features in the current cycle
        self.active_field: Dict[str, TritValue] = {}
        # Sequence patterns: concept -> list of ordered 4-trit wave frames
        self.sequence_web: Dict[str, List[List[TritValue]]] = {}

    def bind_pattern(self, concept: str, feature_weights: Dict[str, int]):
        """Binds a concept across distributed feature nodes rather than a single block."""
        for feature, weight in feature_weights.items():
            if feature not in self.synaptic_web:
                self.synaptic_web[feature] = {}
            self.synaptic_web[feature][concept] = max(-256, min(256, int(weight)))

    def train(self, concept: str, feature: str, weight: int):
        """Trains a single feature -> concept pathway."""
        self.bind_pattern(concept, {feature: weight})

    def bind_sequence(self, concept: str, ordered_waves: List[List[TritValue]]):
        """
        Stores an order-dependent pattern by phase-shifting each step
        by its temporal position (step 0 -> shift 0, step 1 -> shift 1, etc.).
        """
        shifted_frames = [
            HarmonicGates.PHASE_SHIFT(wave, steps=idx)
            for idx, wave in enumerate(ordered_waves)
        ]
        self.sequence_web[concept] = shifted_frames

    def evaluate_sequence(self, incoming_waves: List[List[TritValue]]) -> Dict[str, TritValue]:
        """Scores incoming ordered waves against stored phase-shifted sequences."""
        scores: Dict[str, TritValue] = {}
        incoming_shifted = [
            HarmonicGates.PHASE_SHIFT(wave, steps=idx)
            for idx, wave in enumerate(incoming_waves)
        ]

        for concept, target_frames in self.sequence_web.items():
            if len(incoming_shifted) != len(target_frames):
                scores[concept] = TritValue(0)
                continue

            total_diff = 0
            max_possible_diff = len(target_frames) * 4 * 512
            for inc_w, tgt_w in zip(incoming_shifted, target_frames):
                total_diff += sum(abs(a.value - b.value) for a, b in zip(inc_w, tgt_w))

            # Map similarity to [-256, +256] (+256 = exact match, negative = mismatch)
            similarity = 1.0 - (2.0 * total_diff / max_possible_diff)
            scores[concept] = TritValue(int(similarity * 256))

        return scores

    def stimulate(self, feature: str, intensity: int | TritValue):
        """Injects a signal into the shared field using Exclusive Polarity interference."""
        incoming = intensity if isinstance(intensity, TritValue) else TritValue(intensity)
        if feature in self.active_field:
            self.active_field[feature] = self.active_field[feature].interfere(incoming)
        else:
            self.active_field[feature] = TritValue(incoming.value)

    def resonate(self) -> Dict[str, TritValue]:
        """Evaluates all active features simultaneously to find which pattern emerges."""
        concept_scores: Dict[str, int] = {}
        for feature, signal in self.active_field.items():
            if signal.is_free or feature not in self.synaptic_web:
                continue
            for concept, weight in self.synaptic_web[feature].items():
                resonance = int((signal.value * weight) / 256)
                concept_scores[concept] = concept_scores.get(concept, 0) + resonance

        return {c: TritValue(score) for c, score in concept_scores.items()}

    def resonate_concept(self, concept: str) -> TritValue:
        """Returns the resonance score for a single concept."""
        return self.resonate().get(concept, TritValue(0))

    def clear_field(self):
        self.active_field.clear()
