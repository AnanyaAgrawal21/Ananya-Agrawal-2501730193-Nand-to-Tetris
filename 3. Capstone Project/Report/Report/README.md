# Nand to Tetris Capstone
## Make the Computer Draw a Box

Student: Ananya Agrawal

Roll Number: 2501730193

K = 93

## Personal Requirements

- K mod 3 = 0
- Assembler generates symbols.txt
- K mod 4 = 1
- Box width = 32 pixels
- Box height = 20 rows
- Starting row = 93

## Project Files

- PartA/CPU.hdl
- PartA/Memory.hdl
- PartA/Computer.hdl
- PartB/assembler.py
- PartC/Box.asm
- PartC/Box.hack
- symbols.txt
- Report/Capstone_Report_Template.md

## Run the Assembler

Open VS Code terminal in the Capstone folder.

Run:

python PartB/assembler.py PartC/Box.asm -o PartC/Box.hack

The assembler generates Box.hack and symbols.txt.

## Test Part A

Open HDL files in the Nand2Tetris Hardware Simulator.

Run the official tests:

- CPU.tst
- Memory.tst
- ComputerAdd.tst
- ComputerMax.tst
- ComputerRect.tst

Add actual simulator test results to the report.

## Run Part C

Open Box.hack in the CPU Emulator.

Load the Screen and Keyboard tools.

Press a key to draw the box.

Release the key to clear the box.