from dataclasses import dataclass
from fractions import Fraction
from typing import assert_never


@dataclass
class Equation:
    coefficients: dict[str, Fraction]
    constant: Fraction


def f(v: str | int) -> Fraction:
    match v:
        case str():
            return Fraction(int(v), 1)
        case int():
            return Fraction(v, 1)
        case other:
            assert_never(other)


def parse_line(line: str) -> tuple[Equation, Equation]:
    if "at" in line:
        A = line.split()[0]
        X, Y = line.split()[-1].split(",")
        return Equation({f"{A}x": f(1)}, f(X)), Equation({f"{A}y": f(1)}, f(Y))

    if "from" in line:
        A = line.split()[0]
        src = line.split()[-1]
        X, Y = line.split()[2].split(",")
        return Equation({f"{A}x": f(1), f"{src}x": f(-1)}, f(X)), Equation(
            {f"{A}y": f(1), f"{src}y": f(-1)}, f(Y)
        )

    if "between" in line:
        A, _, _, F, _, S = line.split()
        F, S = sorted([F, S])
        return Equation(
            {f"{A}x": f(2), f"{F}x": f(-1), f"{S}x": f(-1)}, f(0)
        ), Equation({f"{A}y": f(2), f"{F}y": f(-1), f"{S}y": f(-1)}, f(0))


def main():
    x_equations: list[Equation] = []
    y_equations: list[Equation] = []
    with open("input.txt") as f:
        for line in f:
            x_equation, y_equation = parse_line(line)
            x_equations.append(x_equation)
            y_equations.append(y_equation)

    for index in range(len(x_equations)):
        solve_once(x_equations, index)
        solve_once(y_equations, index)


    for x_equation in x_equations:
        if "Xx" in x_equation.coefficients:
            if len(x_equation.coefficients) != 1:
                print("Not evaluated x!")
                return
            x = float(x_equation.constant)

    for y_equation in y_equations:
        if "Xy" in y_equation.coefficients:
            if len(y_equation.coefficients) != 1:
                print("Not evaluated y!")
                return
            y = float(y_equation.constant)

    print(x, y)


def subtract(e1: Equation, e2: Equation, factor: Fraction):
    if factor == 0:
        return
    for k, v in e2.coefficients.items():
        if k not in e1.coefficients:
            e1.coefficients[k] = -factor * v
        else:
            e1.coefficients[k] -= factor * v
        if not e1.coefficients[k]:
            del e1.coefficients[k]

    e1.constant -= factor * e2.constant



def solve_once(equations: list[Equation], pivot: int):
    pivot_equation = equations[pivot]
    if not pivot_equation.coefficients.items():
        return
    pivot_var, pivot_coefficient = next(iter(pivot_equation.coefficients.items()))
    pivot_equation.coefficients = {
        k: v / pivot_coefficient for k, v in pivot_equation.coefficients.items()
    }
    pivot_equation.constant /= pivot_coefficient

    for index, equation in enumerate(equations):
        if index == pivot:
            continue
        factor = equation.coefficients.get(pivot_var, Fraction(0))
        subtract(equation, pivot_equation, factor)


if __name__ == "__main__":
    main()
