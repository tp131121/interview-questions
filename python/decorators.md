# Python Decorators and Closures

## Q1. What is a decorator, and how would you write one?

A decorator is a function that takes another function and returns a new function, usually adding behaviour before or after the original runs. It uses the fact that functions are first-class objects and that an inner function can close over variables from the enclosing scope.

```python
import functools
import time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.4f}s")
        return result
    return wrapper

@timer
def slow():
    time.sleep(0.1)

slow()  # slow took 0.1002s
```

Always use `functools.wraps` so the wrapper keeps the original function's name and docstring — otherwise debugging and introspection break.

## Q2. What is a context manager, and when would you use one?

A context manager guarantees setup and cleanup around a block of code, even if an exception occurs. The `with` statement calls `__enter__` at the start and `__exit__` at the end.

```python
with open("data.txt") as f:
    content = f.read()
# the file is closed here, even if read() raised an error
```

You can write your own with `contextlib.contextmanager` and `yield`, or with a class defining `__enter__` and `__exit__`. Use one whenever a resource must be released — files, database connections, locks — instead of relying on the caller to remember cleanup.
