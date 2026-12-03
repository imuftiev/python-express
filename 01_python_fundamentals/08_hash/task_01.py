def rotate_left(a: int, n: int) -> int:
    """ Циклический сдвиг числа, состояние h = 8 битам. """
    n %= 8
    right = a >> (8 - n)
    left = (a << n) & 0xFF
    result = left | right
    return result


def simple_hash(a: str) -> int:
    """ Реализация простой хэш-функции с использованием алгоритма циклического сдвига. """
    bytes_ = a.encode('utf-8')
    h = 0
    for byte in bytes_:
        h = rotate_left(h, 2)
        h = h ^ byte
    return h


def diffusion(a: int, b: int, c: int, d: int) -> tuple:
    """ Распространение влияния входных битов на выходные называется диффузией (Diffusion). """
    x0 = a ^ b
    x1 = b ^ c
    x2 = d ^ c
    x3 = a ^ d
    return x0, x1, x2, x3

print(diffusion(12, 4, 5, 6))
print(diffusion(12, 4, 5, 7))
