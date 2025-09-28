# TOOD

def generate_memory():
    for i in range(256):
        memory.append("00000000")

def get(address : str):
    return memory[int(address, 2)]

def set(address : str, value : str):
    memory[int(address, 2)] = value

memory = []

#
generate_memory()