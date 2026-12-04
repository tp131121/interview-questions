# Python OOP

## Q1. What is the difference between a class method, a static method, and an instance method?

- **Instance method** (the default): takes `self`, can access instance attributes. Use it for behaviour that depends on the object.
- **Class method** (`@classmethod`): takes `cls`, can access class attributes, and is often used as an alternative constructor.
- **Static method** (`@staticmethod`): takes neither `self` nor `cls`. Use it for a helper function that logically belongs to the class but doesn't need the class or an instance.

```python
class Circle:
    pi = 3.14159

    def __init__(self, radius):
        self.radius = radius

    def area(self):  # instance method
        return self.pi * self.radius ** 2

    @classmethod
    def from_diameter(cls, diameter):
        return cls(diameter / 2)

    @staticmethod
    def is_valid_radius(r):
        return r > 0
```

## Q2. What is inheritance, and what is the difference between `super()` and calling the parent directly?

Inheritance lets a subclass reuse and extend a parent class. `super()` calls the next class in the method resolution order (MRO), which matters with multiple inheritance — it follows the MRO instead of hard-coding one parent, so cooperative multiple inheritance works.

```python
class Animal:
    def speak(self):
        return "..."

class Dog(Animal):
    def speak(self):
        return "Woof! " + super().speak()
```

Prefer `super()` over `Animal.speak(self)` in new code: it is safer when the hierarchy changes, and it is the only correct way to cooperate with mixins.
