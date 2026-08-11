"""Executable mathematical and cycle reference models for RTL verification."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence

ELEMENTS = 16
INT8_MIN = -128
INT8_MAX = 127


def _validate_vector(values: Sequence[int]) -> tuple[int, ...]:
    if len(values) != ELEMENTS:
        raise ValueError(f"expected {ELEMENTS} elements, got {len(values)}")
    converted = tuple(int(value) for value in values)
    if any(value < INT8_MIN or value > INT8_MAX for value in converted):
        raise ValueError("all vector elements must be signed INT8 values")
    return converted


def dot_product_int8(a: Sequence[int], b: Sequence[int]) -> int:
    """Return the full-precision signed 16-element INT8 dot product."""

    a_values = _validate_vector(a)
    b_values = _validate_vector(b)
    return sum(left * right for left, right in zip(a_values, b_values, strict=True))


@dataclass(slots=True)
class M2ReferenceModel:
    """Cycle model matching ``rtl/vectoraccel_m2.sv`` handshake semantics."""

    busy: bool = False
    result_valid: bool = False
    result: int = 0
    _a: tuple[int, ...] = field(default_factory=lambda: (0,) * ELEMENTS)
    _b: tuple[int, ...] = field(default_factory=lambda: (0,) * ELEMENTS)
    _index: int = 0
    _accumulator: int = 0

    def step(
        self,
        *,
        rst_n: bool = True,
        start: bool = False,
        a: Sequence[int] | None = None,
        b: Sequence[int] | None = None,
    ) -> tuple[bool, bool, int]:
        """Advance one rising edge and return ``busy, result_valid, result``."""

        if not rst_n:
            self.busy = False
            self.result_valid = False
            self.result = 0
            self._a = (0,) * ELEMENTS
            self._b = (0,) * ELEMENTS
            self._index = 0
            self._accumulator = 0
            return self.busy, self.result_valid, self.result

        self.result_valid = False
        if not self.busy:
            if start:
                if a is None or b is None:
                    raise ValueError("a and b are required when start is asserted")
                self._a = _validate_vector(a)
                self._b = _validate_vector(b)
                self._index = 0
                self._accumulator = 0
                self.busy = True
        else:
            product = self._a[self._index] * self._b[self._index]
            if self._index == ELEMENTS - 1:
                self.result = self._accumulator + product
                self.result_valid = True
                self.busy = False
            else:
                self._accumulator += product
                self._index += 1
        return self.busy, self.result_valid, self.result

