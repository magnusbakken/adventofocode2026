import abc
from collections.abc import Callable
import math
from typing import List


class State:
    def __init__(self, value):
        self._value = None
        self.digits = list(map(int, str(value)))

    def __str__(self):
        return str(self.value)

    @property
    def value(self) -> int:
        if self._value is None:
            self._value = sum(
                digit * int(math.pow(10, len(self.digits) - idx - 1))
                for idx, digit in enumerate(self.digits)
            )
        return self._value

    def push(self, n: int):
        self.digits.append(n)
        self._value = None

    def pop(self):
        if len(self.digits) > 0 and not (len(self.digits) == 1 and self.digits[0] == 0):
            self.digits.pop()
            self._value = None

    def modify(self, f: Callable[[int], int]):
        self.digits = [int(c) for c in str(f(self.value))]
        self._value = None

    def modify_digits(self, f: Callable[[int], List[int]]):
        new_digits: list[int] = []
        for digit in self.digits:
            new_digits.extend(f(digit))
        self.digits = new_digits
        self._value = None


class Token(abc.ABC):
    def __repr__(self):
        return "[{}]".format(self._inner_repr())

    @abc.abstractmethod
    def eval(self, state: State):
        pass

    @abc.abstractmethod
    def _inner_repr(self):
        pass

    @abc.abstractmethod
    def will_modify(self, state: State) -> bool:
        pass


class AppendToken(Token):
    def __init__(self, value: int):
        self.value = value

    def _inner_repr(self):
        return str(self.value)

    def eval(self, state: State):
        state.push(self.value)

    def will_modify(self, _: State) -> bool:
        return True


class DeleteToken(Token):
    def _inner_repr(self):
        return "bksp"

    def eval(self, state: State):
        state.pop()

    def will_modify(self, state: State) -> bool:
        return state.value != 0


class MultiplyToken(Token):
    def __init__(self, value: int):
        self.value = value

    def _inner_repr(self):
        return "*{}".format(self.value)

    def eval(self, state: State):
        state.modify(lambda n: n * self.value)

    def will_modify(self, state: State) -> bool:
        # assuming self.value isn't 1
        return state.value != 0


class DivideToken(Token):
    def __init__(self, value: int):
        self.value = value

    def _inner_repr(self):
        return "/{}".format(self.value)

    def eval(self, state: State):
        state.modify(lambda n: n // self.value)

    def will_modify(self, state: State) -> bool:
        # assuming self.value isn't 1
        return state.value != 0


class OctalToken(Token):
    def _inner_repr(self):
        return "oct"

    def eval(self, state: State):
        state.modify(lambda n: int(oct(n)[2:]))

    def will_modify(self, state: State) -> bool:
        return state.value > 7


class ReplaceToken(Token):
    def __init__(self, before, after):
        self.before = before
        self.after = after

    def _inner_repr(self):
        return "{}->{}".format(self.before, self.after)

    def eval(self, state: State):
        state.modify_digits(lambda n: [self.after] if n == self.before else [n])

    def will_modify(self, state: State) -> bool:
        return self.before in state.digits
