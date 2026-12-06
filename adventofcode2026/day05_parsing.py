from parsec import *  # type: ignore
from typing import List

from day05_data import *

val = integer.map(AppendToken)
mul = string("*") >> integer.map(MultiplyToken)
div = string("/") >> integer.map(DivideToken)
replace = integer.bind(
    lambda from_: string("->").bind(
        lambda _: integer.map(lambda to_: ReplaceToken(from_, to_))
    )
)
oct_ = string("oct").map(lambda _: OctalToken())
bksp = string("bksp").map(lambda _: DeleteToken())
contents = replace ^ (val | mul | div | oct_ | bksp)
operation = string("[") >> contents << string("]")
program = sepBy(operation, space())


def parse_input(s: str) -> List[Token]:
    return program.parse(s)  # type: ignore
