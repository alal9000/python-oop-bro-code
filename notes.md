-calls to super() borrow code from the parent class, it allows the child class to reuse or extend the parents behaviour

-static methods: A method that belongs to a class rather than any instance. Best for utility functions that do not need access to instance or class data because they do not receive self or cls as a automatic parameter like instance or class methods. ie: def km_to_miles(kilometers): return kilometers \* 0.621371

-abstract classes cannot be instantiated directly and are designed to be subclassed. If an abstract class has an abstract method then the child class must provide the implementation for that method.

-class methods: A method that belongs to a class rather than any instance. They receive cls as the first automatic parameter which represents the class itself. It is best for operations on class-level (non instance) data or when we require access to class itself.

-class variables: A variable that belongs to a class rather than any instance. It is data that is shared among all instances of the class

-instance variables: A variable that belongs to a class instance rather than the class itself. Its usually defined inside the class constructor and its initial values usually passed in when the constructor is called, however they can be given default values inside the constructor so the caller does not need to pass anything in when initializing the object. They also can be defined directly on an exisiting object and not defined inside its constructor.

-instance methods: best for operations on instances of the class (objects)

-magic methods: dunder methods such as `__init__`. They are automatically called by many of Python's built in operations. ie: `__str__` -> defines the string representation of an object -> print(obj), `__eq__` -> defines equality comparison -> print(obj == obj), `__gt__` -> defines greater than comparison -> print(obj > obj). These magic methods basically let you customize how these built in operations / operators work under the hood (ie: <, >, ==, >=, <=)

-the 'in' keyword is a membership operator

-the '[]' is the indexing operator, for dicts we can access a value by key, for list, tuple or string access an element by numeric index, for objects we can customize its behviour with `__getitem__` and `__setitem__`

-the @property decorator allows you to define a method that behaves like an attribute. Its basically a computed attribute which does not store any values but is computed dynamically at runtime. It can be accessed like an attribute (no parethesis). It allows you to add additional logic when reading (add aditional computation on top of exisiting class attributes), writing (add validation logic for setters) or deleting attributes as it gives you getter, setter and deleter methods. In django we are discouraged from using the setter as it interfers with the operation of the ORM but you will see @property getters on models, this is to communicate, this is a read-only attribute that wont change the state of the db and is often used purely for semantic purposes to communicate intent to yourself and other developers ie: we can omit parethesis in our views and templates when we use @property getters which makes our code much cleaner and reads better. Note in django for @property getters we always need to return a value and not give it any parameters except self.

-when you see args in a function definition in python it means we can pass a varying (arbitrary) number of position arguments when we invoke the function. If we preceed the args keyword with \* this is the packing operator which collects those arguments inside a tuple, if we see \*\* we pack the args inside a dictionary. We use 'args' for positional args and 'kwargs' for keyword args but these are not special keywords, just a pythonic naming convention of collecting positional or keyword args and putting them inside a tuple or dictionary respectively.
