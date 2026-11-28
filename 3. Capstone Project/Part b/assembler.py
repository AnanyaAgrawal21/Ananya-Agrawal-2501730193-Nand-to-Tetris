#!/usr/bin/env python3

import argparse
import re
from pathlib import Path

PREDEFINED = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    **{f"R{i}": i for i in range(16)},
    "SCREEN": 16384,
    "KBD": 24576,
}

DEST = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111",
}

JUMP = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}

COMP = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "M": "1110000",
    "!D": "0001101",
    "!A": "0110001",
    "!M": "1110001",
    "-D": "0001111",
    "-A": "0110011",
    "-M": "1110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "M+1": "1110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "M-1": "1110010",
    "D+A": "0000010",
    "D+M": "1000010",
    "D-A": "0010011",
    "D-M": "1010011",
    "A-D": "0000111",
    "M-D": "1000111",
    "D&A": "0000000",
    "D&M": "1000000",
    "D|A": "0010101",
    "D|M": "1010101",
}


def clean(source):
    lines = []

    for line_number, line in enumerate(source.splitlines(), 1):
        line = line.split("//", 1)[0].strip()

        if line:
            lines.append((line_number, line))

    return lines


def assemble(source):
    lines = clean(source)
    symbols = dict(PREDEFINED)

    rom_address = 0

    # First pass: find labels
    for line_number, instruction in lines:

        if instruction.startswith("(") and instruction.endswith(")"):

            label = instruction[1:-1].strip()

            if not label:
                raise ValueError(
                    f"Line {line_number}: invalid label"
                )

            if label in symbols:
                raise ValueError(
                    f"Line {line_number}: duplicate label {label}"
                )

            symbols[label] = rom_address

        else:
            rom_address += 1

    # Second pass: translate instructions
    ram_address = 16
    output = []

    for line_number, instruction in lines:

        if instruction.startswith("(") and instruction.endswith(")"):
            continue

        # A-instruction
        if instruction.startswith("@"):

            token = instruction[1:].strip()

            if token.isdigit():
                value = int(token)

            else:
                if token not in symbols:
                    symbols[token] = ram_address
                    ram_address += 1

                value = symbols[token]

            if not 0 <= value <= 32767:
                raise ValueError(
                    f"Line {line_number}: address out of range"
                )

            output.append(f"{value:016b}")

        # C-instruction
        else:

            instruction = instruction.replace(" ", "")

            if ";" in instruction:
                left, jump = instruction.split(";", 1)
            else:
                left = instruction
                jump = ""

            if "=" in left:
                dest, comp = left.split("=", 1)
            else:
                dest = ""
                comp = left

            if dest not in DEST:
                raise ValueError(
                    f"Line {line_number}: invalid destination"
                )

            if comp not in COMP:
                raise ValueError(
                    f"Line {line_number}: invalid computation {comp}"
                )

            if jump not in JUMP:
                raise ValueError(
                    f"Line {line_number}: invalid jump"
                )

            machine_code = (
                "111"
                + COMP[comp]
                + DEST[dest]
                + JUMP[jump]
            )

            output.append(machine_code)

    return output, symbols


def main():

    parser = argparse.ArgumentParser(
        description="Hack Assembly Language Assembler"
    )

    parser.add_argument("asm", type=Path)
    parser.add_argument("-o", "--output", type=Path)

    args = parser.parse_args()

    try:

        source = args.asm.read_text(encoding="utf-8")

        binary, symbols = assemble(source)

        output_file = args.output or args.asm.with_suffix(".hack")

        output_file.write_text(
            "\n".join(binary) + "\n",
            encoding="utf-8"
        )

        # Personal feature: K = 93, K mod 3 = 0
        symbol_file = Path("symbols.txt")

        symbol_file.write_text(
            "\n".join(
                f"{name}={address}"
                for name, address in sorted(
                    symbols.items(),
                    key=lambda item: (item[1], item[0])
                )
            ) + "\n",
            encoding="utf-8"
        )

        print(
            f"Success: {len(binary)} instructions "
            f"written to {output_file}"
        )

        print("symbols.txt generated successfully")

    except (ValueError, OSError) as error:
        raise SystemExit(str(error))


if __name__ == "__main__":
    main()