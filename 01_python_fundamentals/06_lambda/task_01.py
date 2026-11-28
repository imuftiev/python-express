square = lambda x: pow(x, 2)
print(square(2))  # Return value: 4

add = lambda a, b: a + b
print(add(5, 6))  # Return value: 11

length = lambda x: len(x)
print(length('Hello'))  # Return value: 5

is_even = lambda x: x % 2 == 0
print(is_even(4))  # Return value: True
print(is_even(5))  # Return value: False

get_max = lambda a, b: max(a, b)
print(get_max(7, 2))  # Return value: 7
print(get_max(3, 9))  # Return value: 9

numbers = [2, 1, -9, 3, 6, 5]
print(sorted(numbers, key=lambda num: -num))
