import sc_cpu as string_computer

if __name__ == "__main__":
    string_computer.execute_program([
        "00000001 00000001 00000011", # mov eax, 3
        "00000100 00000001 00000001", # add eax, 1
    ])
    print(string_computer.get_register_value("00000001"))