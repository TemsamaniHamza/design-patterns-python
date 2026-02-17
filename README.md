# 🎨 Design Patterns in Python

A comprehensive guide to common design patterns implemented in Python 3, with practical examples and detailed explanations.

## 📚 What are Design Patterns?

Design patterns are reusable solutions to common problems in software design. They represent best practices and provide a shared vocabulary for developers to communicate about software architecture.

## 🗂️ Patterns Included

### Creational Patterns
These patterns deal with object creation mechanisms.

- **[Factory Pattern](src/factory.py)** - Creates objects without specifying their exact classes
- **[Builder Pattern](src/builder.py)** - Constructs complex objects step by step
- **[Singleton Pattern](src/singleton.py)** - Ensures a class has only one instance

### Behavioral Patterns
These patterns focus on communication between objects.

- **[Observer Pattern](src/observer.py)** - Notifies multiple objects about state changes
- **[Iterator Pattern](src/iterator.py)** - Provides sequential access to elements
- **[Strategy Pattern](src/strategy.py)** - Defines interchangeable algorithms

### Structural Patterns
These patterns deal with object composition and relationships.

- **[Adapter Pattern](src/adapter.py)** - Makes incompatible interfaces work together
- **[Facade Pattern](src/facade.py)** - Provides a simplified interface to complex subsystems

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd design-patterns-python

# No additional dependencies required - uses only Python standard library!
```

### Running Examples

Each pattern file can be run independently:

```bash
# Run all patterns
python src/main.py

# Run individual patterns
python src/factory.py
python src/builder.py
python src/singleton.py
# ... and so on
```

## 📖 Pattern Details

### Factory Pattern
**Problem**: You need to create objects but don't want to specify their exact classes.  
**Solution**: Define an interface for creating objects, let subclasses decide which class to instantiate.  
**Use Case**: Creating different types of notifications (Email, SMS, Push) based on user preference.

### Builder Pattern
**Problem**: Complex object creation with many optional parameters.  
**Solution**: Separate construction from representation, build objects step-by-step.  
**Use Case**: Building a custom computer with various components, creating complex database queries.

### Singleton Pattern
**Problem**: Need exactly one instance of a class (e.g., configuration, logging).  
**Solution**: Ensure a class has only one instance and provide global access to it.  
**Use Case**: Database connection pool, application configuration, logging system.

### Observer Pattern
**Problem**: When one object changes state, multiple dependent objects need to be notified.  
**Solution**: Define one-to-many dependency between objects.  
**Use Case**: Event handling systems, publish-subscribe systems, model-view updates.

### Iterator Pattern
**Problem**: Need to access elements sequentially without exposing internal structure.  
**Solution**: Provide a way to access elements one by one without exposing representation.  
**Use Case**: Traversing collections, paginated data, custom data structures.

### Strategy Pattern
**Problem**: Need to switch between different algorithms at runtime.  
**Solution**: Define a family of algorithms, encapsulate each one, make them interchangeable.  
**Use Case**: Payment methods, sorting algorithms, compression algorithms.

### Adapter Pattern
**Problem**: Two incompatible interfaces need to work together.  
**Solution**: Create a wrapper that translates one interface to another.  
**Use Case**: Integrating third-party libraries, legacy code integration, API wrappers.

### Facade Pattern
**Problem**: Complex subsystem with many classes is hard to use.  
**Solution**: Provide a simplified interface to a complex subsystem.  
**Use Case**: Library APIs, framework interfaces, complex system operations.

## 🎯 When to Use Each Pattern

| Pattern | Use When |
|---------|----------|
| **Factory** | Object creation logic is complex or may change |
| **Builder** | Object has many optional parameters or complex construction |
| **Singleton** | Only one instance should exist globally |
| **Observer** | Changes to one object require updating others |
| **Iterator** | Need to traverse a collection without exposing internals |
| **Strategy** | Multiple algorithms exist for the same task |
| **Adapter** | Need to use incompatible interfaces together |
| **Facade** | Want to simplify a complex subsystem |

## 💡 Best Practices

1. **Don't Overuse Patterns** - Use patterns when they solve a real problem, not just for the sake of using them
2. **Understand the Problem First** - Know what problem the pattern solves before applying it
3. **Keep It Simple** - Patterns should simplify your code, not complicate it
4. **Combine Patterns** - Patterns often work together (e.g., Factory + Singleton)
5. **Python-Specific** - Some patterns are simpler in Python due to language features

## 📝 Code Quality

All examples follow:
- PEP 8 style guidelines
- Clear naming conventions
- Comprehensive docstrings
- Type hints where appropriate
- Practical, real-world examples

## 🤝 Contributing

Feel free to:
- Add more patterns
- Improve existing examples
- Add unit tests
- Enhance documentation

## 📚 Further Reading

- **"Design Patterns: Elements of Reusable Object-Oriented Software"** by Gang of Four
- **"Head First Design Patterns"** by Freeman & Robson
- **Python-specific**: "Python in Practice" by Mark Summerfield

## 📄 License

This project is open source and available for educational purposes.

---

**Made with ❤️ for learning and sharing knowledge**

*Connect with me on [LinkedIn](https://linkedin.com/in/your-profile)*