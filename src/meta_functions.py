
def string_to_binary(input_string : str):
    binary_string = ""
    for c in input_string:
        binary_string += format(ord(c), "08b") + " "
    return binary_string