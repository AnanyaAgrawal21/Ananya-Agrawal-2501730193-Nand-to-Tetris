# Capstone Project: Make the Computer Draw a Box

**Course:** Nand to Tetris – I (ETCCNT301)

**Student:** Ananya Agrawal

**Roll Number:** 2501730193

**K:** 93

**K mod 3:** 0 — symbols.txt feature

**K mod 4:** 1 — Box width 32 pixels

## Part A — Computer Construction

I implemented CPU.hdl, Memory.hdl and Computer.hdl using the course chips.

The computer connects the CPU, memory and ROM to execute Hack machine instructions.

Official test results:

- CPU.tst: Attach actual test result
- Memory.tst: Attach actual test result
- ComputerAdd.tst: Attach actual test result
- ComputerMax.tst: Attach actual test result
- ComputerRect.tst: Attach actual test result

Built-in chips used include RAM16K, Screen, Keyboard,
ROM32K, ARegister, DRegister, ALU and PC.

## Part B — Python Assembler

The assembler converts Hack assembly language into
16-bit binary machine instructions.

It uses a two-pass algorithm.

In the first pass, comments and blank lines are removed.
Labels are identified and assigned ROM addresses.

In the second pass, A-instructions and C-instructions
are converted into binary machine code.

Variables are assigned RAM addresses starting from 16.

My personal feature is based on K = 93.

Since K mod 3 = 0, the assembler saves all predefined
symbols, labels and variables with their addresses
in symbols.txt.

## Part C — Box Program

The Box.asm program checks the memory-mapped keyboard.

When a key is pressed, it draws a black box.

When the key is released, it clears the box.

The box starts at screen row 93.

The box height is 20 rows.

The box width is 32 pixels.

One screen row contains 32 words, and one word
contains 16 pixels.

Starting address:

SCREEN + 32 × 93 = 19360

The box uses two words per row.

Total words used:

20 × 2 = 40 words

Attach the CPU Emulator result showing the box.

## Mistake Fixed

One mistake I fixed was calculating the starting
screen address incorrectly.

A screen row contains 32 words, so the correct
starting address is SCREEN + 32 × 93 = 19360.

I also checked that the box uses two words per row
to achieve a width of 32 pixels.

## Conclusion

This capstone helped me understand HDL computer
construction, assembly language, machine-code
translation, memory-mapped I/O and debugging
in the Hack computer platform.