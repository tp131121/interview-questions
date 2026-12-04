# Python Basics

## Q1. What is the difference between a list and a tuple?

A **list** is mutable — you can change, add, or remove elements after creating it. A **tuple** is immutable — once created, its elements cannot change. Tuples are slightly faster, use less memory, and can be used as dictionary keys, while lists cannot (because they are unhashable).

```python
my_list = [1, 2, 3]
my_list.append(4)      # works

my_tuple = (1, 2, 3)
# my_tuple.append(4)   # AttributeError: 'tuple' object has no attribute 'append'
```

Use a tuple for fixed collections (e.g. coordinates, a database row); use a list when the collection will change.

## Q2. What are list comprehensions, and when should you use them?

A list comprehension builds a list in one readable line instead of a loop with `append`. It is faster than an explicit loop and is the idiomatic Python style for simple transformations and filters.

```python
squares = [x * x for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]
```

Avoid them when the logic gets complicated — if a comprehension needs nested conditions or side effects, a plain loop is clearer. The same idea works for dicts (`{k: v for ...}`) and sets.

## Q3. What is a generator, and why use one instead of a list?

A generator produces values lazily, one at a time, instead of building the whole list in memory. It is created with `yield` or a generator expression.

```python
def count_up(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for x in count_up(3):
    print(x)  # 1, 2, 3 — nothing is stored in a list
```

Use a generator when you process a large or infinite sequence and only need each item once — for example, reading a large file line by line. The trade-off is that a generator can only be iterated once.
