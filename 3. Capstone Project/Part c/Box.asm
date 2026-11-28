
// Ananya Agrawal
// Roll No: 2501730193
// K = 93
// Width = 32 pixels, Height = 20 rows

(START)
    @KBD
    D=M
    @PAINT
    D;JNE

    @CLEAR
    0;JMP

(PAINT)
    @19360
    D=A
    @R13
    M=D

    @20
    D=A
    @R14
    M=D

(PAINT_ROW)
    // First 16 pixels
    @R13
    A=M
    M=-1

    // Second 16 pixels
    @R13
    D=M
    @1
    A=D+A
    M=-1

    // Move to the next screen row
    @R13
    D=M
    @32
    D=D+A
    @R13
    M=D

    // Decrease row counter
    @R14
    MD=M-1
    @PAINT_ROW
    D;JGT

    @START
    0;JMP

(CLEAR)
    @19360
    D=A
    @R13
    M=D

    @20
    D=A
    @R14
    M=D

(CLEAR_ROW)
    // Clear first 16 pixels
    @R13
    A=M
    M=0

    // Clear second 16 pixels
    @R13
    D=M
    @1
    A=D+A
    M=0

    // Move to the next screen row
    @R13
    D=M
    @32
    D=D+A
    @R13
    M=D

    // Decrease row counter
    @R14
    MD=M-1
    @CLEAR_ROW
    D;JGT

    @START
    0;JMP
