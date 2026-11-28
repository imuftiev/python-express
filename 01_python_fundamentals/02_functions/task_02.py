from typing import Callable


def decorator(func: Callable):
    def wrapper():
        print('Before')
        func()
        print('After')
    return wrapper

@decorator
def hello():
    print('Hello!')

some_func = decorator(hello) # -> Returned function object wrapper
some_func() # Call wrapper()