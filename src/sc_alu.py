import sc_logic_gates as lg

# Abstractions
def add(s1, s2):
    s3 = ""
    carry = "0"
    i = len(s1) - 1
    while i >= 0:
        stringbit1 = s1[i]
        stringbit2 = s2[i]

        bit3, carry = adder(stringbit1, stringbit2, carry)
        s3 = bit3 + s3
        i -= 1
    return s3

# Hardware
def adder(stringbit1, stringbit2, carry_in):
    carry_out = "0"
    s = ""

    xor1_result = lg.stringbit_xor(stringbit1, stringbit2)
    and1_result = lg.stringbit_and(stringbit1, stringbit2)
    and2_result = lg.stringbit_and(xor1_result, carry_in)

    carry_out = lg.stringbit_or(and1_result, and2_result)
    s = lg.stringbit_xor(xor1_result, carry_in)

    return [s, carry_out]