def pack_data(*args):
    """
    Packs a variable number of arguments into a tuple.

    Parameters:
        *args: Any number of positional arguments of any type.

    Returns:
        tuple: A tuple containing all the provided arguments.
    """
    return args


def unpack_data(data_tuple):
    """
    Unpacks a tuple and prints each element.

    Parameters:
        data_tuple (tuple): The tuple to unpack.

    Returns:
        None
    """
    print("Unpacking data:")
    for index, item in enumerate(data_tuple, start=1):
        print(f"Element {index}: {item}")


def process_data(*args):
    """
    Processes variable input data by packing it into a tuple
    and then unpacking and printing each element.

    Parameters:
        *args: Any number of positional arguments of any type.

    Returns:
        None
    """
    packed = pack_data(*args)
    print("Packed Data:", packed)
    unpack_data(packed)


# ------------------ TEST CASES ------------------

# Test with integers
print("Test 1: Integers")
process_data(1, 2, 3, 4)

print("\n------------------\n")

# Test with mixed data types
print("Test 2: Mixed Types")
process_data(10, "hello", 3.14, True)

print("\n------------------\n")

# Test with strings
print("Test 3: Strings")
process_data("apple", "banana", "cherry")

print("\n------------------\n")

# Test with no arguments
print("Test 4: No Arguments")
process_data()