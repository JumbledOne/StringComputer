
def stringbit_and(a, b): return "1" if a == "1" and b == "1" else "0"
def stringbit_or(a, b): return "1" if a == "1" or b == "1" else "0"
def stringbit_not(a): return "0" if a == "1" else "1"

def stringbit_nand(a, b): return stringbit_not(stringbit_and(a, b))

def stringbit_xor(a, b):
    nand_result = stringbit_nand(a, b)
    or_result = stringbit_or(a, b)
    return stringbit_and(nand_result, or_result)