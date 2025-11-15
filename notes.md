-calls to super() borrow code from the parent class, it allows the child class to reuse or extend the parents behviour

-static methods: A method that belongs to a class rather than any object from that class. Best for utility functions that do not need to rely on instance or class data because they do not receive self or cls as a automatic parameter. ie: def km_to_miles(kilometers): return kilometers \* 0.621371

-abstract classes cannot be instantiated directly and are designed to be subclassed. If an abstract class has an abstract method then the child class must provide the implementation for that method.
