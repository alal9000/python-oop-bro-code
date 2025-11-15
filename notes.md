-calls to super() borrow code from the parent class, it allows the child class to reuse or extend the parents behaviour

-static methods: A method that belongs to a class rather than any instance. Best for utility functions that do not need access to instance or class data because they do not receive self or cls as a automatic parameter like instance or class methods. ie: def km_to_miles(kilometers): return kilometers \* 0.621371

-abstract classes cannot be instantiated directly and are designed to be subclassed. If an abstract class has an abstract method then the child class must provide the implementation for that method.

-class methods: A method that belongs to a class rather than any instance. They receive cls as the first automatic parameter which represents the class itself. It is best for operations on class-level (non instance) data or when we require access to class itself.

-class variables: A variable that belongs to a class rather than any instance. It is data that is shared among all instances of the class

-instance variables: A variable that belongs to a class instance rather than the class itself. Its usually defined inside the class constructor and its initial values usually passed in when the constructor is called, however they can be given default values inside the constructor so the caller does not need to pass anything in when initializing the object. They also can be defined directly on an exisiting object and not defined inside its constructor.

-instance methods: best for operations on instances of the class (objects)
