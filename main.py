"""Нарисовать диаграмму из символов в терминале."""

import argparse
import math


def parse_value(value: str) -> tuple[str, float]:
    label, separator, raw_number = value.partition("=")
    if not separator or not label.strip():
        raise argparse.ArgumentTypeError("Введите пару в формате метка=число.")
    try:
        number = float(raw_number.replace(",", "."))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Введите число после знака равенства.") from exc
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("Число должно быть конечным и неотрицательным.")
    return label.strip(), number


def main() -> None:
    parser = argparse.ArgumentParser(description="Столбчатая диаграмма в терминале")
    parser.add_argument("values", type=parse_value, nargs="+", metavar="МЕТКА=ЧИСЛО")
    parser.add_argument("--width", type=int, default=30, help="максимальная ширина столбца")
    args = parser.parse_args()
    if not 1 <= args.width <= 100:
        parser.error("Ширина должна быть от 1 до 100.")

    peak = max(number for _, number in args.values)
    label_width = max(len(label) for label, _ in args.values)
    for label, number in args.values:
        length = round(number / peak * args.width) if peak else 0
        print(f"{label:<{label_width}} | {'#' * length:<{args.width}} {number:g}")


if __name__ == "__main__":
    main()
