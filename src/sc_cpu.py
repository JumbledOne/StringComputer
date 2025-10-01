import sc_alu as alu
import sc_memory as mem
import sc_logic_gates as lg

program_counter = "00000000"
registers = [
    "00000000", #0 eax
    "00000000", #1 ebx
    "00000000", #2 ecx
    "00000000", #3 esi
    "00000000", #4 edi
    "00000000", #5 esp
    "00000000" #6 ebp
]
def set_register_value(address : str, value : str):
    registers[int(address, 2)] = value

def get_register_value(address : str):
    return registers[int(address, 2)]

flags = {
    "zero" : "0", #zf
    "carry" : "0", #cf # subtrahend > 1 if this is 1
}

#########

def execute_program(program):
    global program_counter
    while(True):
        # Halt
        if program_counter == "h":
            program_counter = "000000"
            return
        # Fetch
        instruction = program[int(program_counter, 2)]
        program_counter = alu.add(program_counter, "00000001")
        # Decode
        execute(instruction)
        

# Example
# [
def execute(instruction : str):
    global program_counter
    global registers
    instruction_bytes = instruction.split(" ")
    opcode = instruction_bytes[0]
    match opcode:
        case "00000000": # Do nothing
            pass
        case "00000001": # Set register value
            register = instruction_bytes[1]
            value = instruction_bytes[2]
            set_register_value ( register, value)
        case "00000010": # Store directly to address:
            address = instruction_bytes[1]
            value = instruction_bytes[2]
            mem.set(address, value)
        case "00000011": # Store to address from register
            value = get_register_value(instruction_bytes[1])
            mem.set(instruction_bytes[2], value)
        case "00000100": # Add to register
            reg_value = get_register_value(instruction_bytes[1])
            value = instruction_bytes[2]
            new_value = alu.add(reg_value, value)
            set_register_value(instruction_bytes[1], new_value)
        case "00000101": # Subtract to register
            reg_value = get_register_value(instruction_bytes[1])
            value = instruction_bytes[2]
            new_value = alu.subtract(reg_value, value)
            set_register_value(instruction_bytes[1], new_value)
        case "00000110": # Multiply to register
            reg_value = get_register_value(instruction_bytes[1])
            value = instruction_bytes[2]
            new_value = alu.multiply(reg_value, value)
            set_register_value(instruction_bytes[1], new_value)
        case "00000111": # Divide to register
            reg_value = get_register_value(instruction_bytes[1])
            value = instruction_bytes[2]
            new_value = alu.divide(reg_value, value)
            set_register_value(instruction_bytes[1], new_value)
        case "00001000": # Compare
            r1 = get_register_value(instruction_bytes[1])
            r2 = get_register_value(instruction_bytes[2])
            difference = alu.subtract(r1, r2)
            if difference == "00000000":
                flags["zero"] = "1"
            else:
                flags["zero"] = "0"
            flags["carry"] = alu.carry
        case "00001001": # Jump
            program_counter = instruction_bytes[1]
        case "00001010": # Jump greater than
            if flags["carry"] == "1":
                program_counter = instruction_bytes[1]
        case "00001011": # Jump less than
            if flags["carry"] == "0":
                program_counter = instruction_bytes[1]
        case "00001100": # Jump equal
            if flags["zero"] == "0":
                program_counter = instruction_bytes[1]
        case "00001101": # Jump not equal
            if flags["zero"] == "1":
                program_counter = instruction_bytes[1]
        case "00001110": # Jump greater than or equal
            if flags["carry"] == "1" or flags["zero"] == "1":
                program_counter = instruction_bytes[1]
        case "00001111": # Jump less than or equal
            if flags["carry"] == "0" or flags["zero"] == "1":
                program_counter = instruction_bytes[1]
        case "11111111":
            program_counter = "h"
