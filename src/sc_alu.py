import sc_logic_gates as lg

carry = "0"

# Abstractions
# Basic Operations
def add(s1, s2):
    global carry
    carry = "0" # Don't forget to reset.  Causes bug otherwise :D
    s3 = ""
    i = len(s1) - 1 # Move backwards
    while i >= 0:
        stringbit1 = s1[i]
        stringbit2 = s2[i]

        bit3, carry = adder(stringbit1, stringbit2)
        s3 = bit3 + s3
        i -= 1
    return s3

def subtract(s1, s2):
    # Two's complement
    s2_twos_complement = ""
    for bit in s2:
        s2_twos_complement += lg.stringbit_not(bit)
    s2_twos_complement = add(s2_twos_complement, "00000001")
    return add(s1, s2_twos_complement)

def multiply(s1, s2):
    result = "00000000"
    bitshifted_s1 = str(s1)
    for i in range(len(s2) - 1, 0, -1):
        if s2[i] == "1":
            # Bitshift then add
            bitshifted_s1 = bitshift_left(bitshifted_s1)
            result = add(result, bitshifted_s1)
    return result
            
def divide(s1, s2): # dividend, divisor
    if s2 == "00000000":
        return "00000000" # Should probably throw an error
    
    result = ""
    subtrahend = "00000000"
    for i in range(len(s1)): # Goes through the dividend
        # Bring down a new digit
        dividend_bit = s1[i]
        subtrahend = subtrahend[1:] + dividend_bit

        difference = subtract(subtrahend, s2)
        #print(s1[i], subtrahend)
        if carry == "1":
            result += "1"
            subtrahend = difference
        else:
            result += "0"

        
    return result

# Other
def bitshift_left(s1):
    result = s1[1:] + "0"
    return result

# Hardware
def adder(stringbit1, stringbit2):
    carry_out = "0"
    s = ""

    xor1_result = lg.stringbit_xor(stringbit1, stringbit2)
    and1_result = lg.stringbit_and(stringbit1, stringbit2)
    and2_result = lg.stringbit_and(xor1_result, carry)

    carry_out = lg.stringbit_or(and1_result, and2_result)
    s = lg.stringbit_xor(xor1_result, carry)

    return [s, carry_out]