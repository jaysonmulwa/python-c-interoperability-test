import ctypes

# Load the shared library
# For Windows, use 'myclibrary.dll', for Linux or Mac use './libmyclibrary.so'
lib = ctypes.CDLL('./libmain.so')

# Call the `greet` function (no arguments)
lib.greet()

# Define the argument types and return type for the `add` function
lib.add.argtypes = (ctypes.c_int, ctypes.c_int)
lib.add.restype = ctypes.c_int

# Call the `add` function with arguments
result = lib.add(3, 5)
print(f"The sum is: {result}")
