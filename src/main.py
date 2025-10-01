import sc_cpu as string_computer

if __name__ == "__main__":
    #a = meta_functions.string_to_binary("""mov eax, 1""")
    string_computer.execute_program([
        "00000001 00000010 00001000",# mov ebx, 30 ; target number
        "00000001 00000001 00000000",# mov eax, 0 ; initializes accumulator
        "00000100 00000001 00000001",# add eax, 1 ; add 1
        "00001000 00000001 00000010",# cmp eax, ebx
        "00001011 00000010",# jl 2 ; jumps to line 3 or index 2
        "00000111 00000001 00000010", # div eax, 2 
        "11111111" # Halt
    ])
    print(string_computer.get_register_value("00000001")) # Prints eax