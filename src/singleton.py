"""
SINGLETON PATTERN - Creational Design Pattern

Intent:
    Ensure a class has only one instance and provide a global point of access to it.

Problem it solves:
    - Need exactly one instance of a class (e.g., database connection, configuration)
    - Provide global access point without using global variables
    - Control instantiation (lazy initialization, thread safety)

Real-world analogy:
    Think of a country's government. There's only one president at a time,
    and everyone in the country refers to the same person when they say "the president."
    You can't create a second president - there's only one instance.

When to use:
    - Database connections
    - Configuration managers
    - Logging systems
    - Cache managers
    - Thread pools
    - Device drivers

⚠️ CAUTION:
    Singleton is often considered an anti-pattern because it introduces global state.
    Use it carefully and only when truly needed!
"""

import threading
from typing import Dict, Any, Optional


# Method 1: Using __new__ (Classic Python approach)
class DatabaseConnection:
    """
    Singleton for managing database connections.
    
    This ensures only one database connection exists throughout the application,
    preventing resource waste and connection conflicts.
    
    Implementation uses __new__ method to control instance creation.
    """
    
    _instance: Optional['DatabaseConnection'] = None
    _lock: threading.Lock = threading.Lock()
    
    def __new__(cls):
        """
        Control instance creation.
        
        This method is called before __init__ and controls object creation.
        If an instance exists, return it. Otherwise, create a new one.
        """
        if cls._instance is None:
            # Thread-safe instance creation
            with cls._lock:
                # Double-checked locking pattern
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """
        Initialize the database connection.
        
        This only runs once, even if __new__ is called multiple times.
        """
        if self._initialized:
            return
        
        self._initialized = True
        self._connection_string = "postgresql://localhost:5432/mydb"
        self._connected = False
        print("🔌 Initializing database connection...")
        self._connect()
    
    def _connect(self):
        """Simulate connecting to database."""
        print(f"   Connecting to: {self._connection_string}")
        self._connected = True
        print("   ✓ Database connected successfully!")
    
    def query(self, sql: str) -> str:
        """
        Execute a database query.
        
        Args:
            sql: SQL query string
            
        Returns:
            Query result (simulated)
        """
        if not self._connected:
            raise RuntimeError("Not connected to database")
        return f"Executing: {sql}"
    
    def get_status(self) -> str:
        """Get connection status."""
        return "Connected" if self._connected else "Disconnected"
    
    @classmethod
    def get_instance(cls) -> 'DatabaseConnection':
        """
        Alternative way to get the singleton instance.
        More explicit than calling the constructor.
        """
        return cls()


# Method 2: Using a metaclass (Advanced Python approach)
class SingletonMeta(type):
    """
    Metaclass for creating Singleton classes.
    
    A metaclass is a class whose instances are classes.
    This metaclass ensures any class using it becomes a Singleton.
    """
    
    _instances: Dict[type, Any] = {}
    _lock: threading.Lock = threading.Lock()
    
    def __call__(cls, *args, **kwargs):
        """
        Control instance creation when class is called.
        
        This is called when you do MyClass() and before __init__.
        """
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]


class Logger(metaclass=SingletonMeta):
    """
    Singleton logger using metaclass approach.
    
    This ensures all parts of the application use the same logger instance.
    """
    
    def __init__(self):
        """Initialize the logger."""
        self._log_level = "INFO"
        self._logs = []
        print("📝 Logger initialized")
    
    def set_log_level(self, level: str):
        """Set the logging level."""
        self._log_level = level
        print(f"   Log level set to: {level}")
    
    def log(self, message: str, level: str = "INFO"):
        """
        Log a message.
        
        Args:
            message: The message to log
            level: Log level (INFO, WARNING, ERROR)
        """
        log_entry = f"[{level}] {message}"
        self._logs.append(log_entry)
        print(f"   {log_entry}")
    
    def get_logs(self):
        """Get all logged messages."""
        return self._logs


# Method 3: Using a decorator (Pythonic approach)
def singleton(cls):
    """
    Singleton decorator.
    
    This is a function decorator that makes any class a Singleton.
    Most Pythonic and flexible approach.
    
    Usage:
        @singleton
        class MyClass:
            pass
    """
    instances = {}
    lock = threading.Lock()
    
    def get_instance(*args, **kwargs):
        if cls not in instances:
            with lock:
                if cls not in instances:
                    instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    
    return get_instance


@singleton
class AppConfig:
    """
    Application configuration using decorator approach.
    
    Stores global application settings that should be consistent
    across the entire application.
    """
    
    def __init__(self):
        """Initialize configuration with default values."""
        self._config: Dict[str, Any] = {
            "app_name": "My Application",
            "version": "1.0.0",
            "debug": False,
            "max_connections": 100,
        }
        print("⚙️  Configuration initialized with defaults")
    
    def set(self, key: str, value: Any):
        """
        Set a configuration value.
        
        Args:
            key: Configuration key
            value: Configuration value
        """
        self._config[key] = value
        print(f"   Config updated: {key} = {value}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get a configuration value.
        
        Args:
            key: Configuration key
            default: Default value if key doesn't exist
            
        Returns:
            Configuration value or default
        """
        return self._config.get(key, default)
    
    def get_all(self) -> Dict[str, Any]:
        """Get all configuration values."""
        return self._config.copy()
    
    @staticmethod
    def get_instance() -> 'AppConfig':
        """
        Get the singleton instance.
        
        Note: With decorator approach, just call AppConfig() directly.
        This method is provided for API consistency.
        """
        return AppConfig()


# Method 4: Module-level Singleton (Simplest Python approach)
# In Python, modules are singletons by nature!
# Just define your class at module level and import it.

class _CacheManager:
    """
    Simple cache manager.
    
    This is private (starts with _) and we expose a single instance below.
    This is the simplest form of Singleton in Python.
    """
    
    def __init__(self):
        """Initialize the cache."""
        self._cache: Dict[str, Any] = {}
        print("💾 Cache manager initialized")
    
    def set(self, key: str, value: Any, ttl: int = 3600):
        """
        Store a value in cache.
        
        Args:
            key: Cache key
            value: Value to cache
            ttl: Time to live in seconds
        """
        self._cache[key] = {"value": value, "ttl": ttl}
        print(f"   Cached: {key} (TTL: {ttl}s)")
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get a value from cache.
        
        Args:
            key: Cache key
            
        Returns:
            Cached value or None if not found
        """
        if key in self._cache:
            return self._cache[key]["value"]
        return None
    
    def clear(self):
        """Clear all cached values."""
        self._cache.clear()
        print("   Cache cleared")


# Single instance at module level - this is the Singleton!
cache_manager = _CacheManager()


# Example usage
def demonstrate_singleton_pattern():
    """Demonstrate the singleton pattern with practical examples."""
    
    print("=" * 70)
    print("SINGLETON PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Database Connection Singleton
    print("Example 1: Database Connection Singleton\n")
    
    db1 = DatabaseConnection()
    print()
    db2 = DatabaseConnection.get_instance()
    print()
    
    # Both variables reference the same instance
    print(f"db1 is db2: {db1 is db2}")  # True
    print(f"db1 id: {id(db1)}")
    print(f"db2 id: {id(db2)}")
    print()
    
    print("-" * 70)
    print()
    
    # Example 2: Logger Singleton
    print("Example 2: Logger Singleton (Metaclass approach)\n")
    
    logger1 = Logger()
    print()
    logger1.log("Application started")
    logger1.log("User logged in", "INFO")
    print()
    
    # Get logger from another part of the application
    logger2 = Logger()
    logger2.log("Processing request", "INFO")
    print()
    
    print(f"logger1 is logger2: {logger1 is logger2}")  # True
    print(f"Total logs: {len(logger1.get_logs())}")
    print()
    
    print("-" * 70)
    print()
    
    # Example 3: Configuration Singleton
    print("Example 3: Configuration Singleton (Decorator approach)\n")
    
    config1 = AppConfig()
    print()
    config1.set("app_name", "Design Patterns Demo")
    config1.set("version", "2.0.0")
    config1.set("debug", True)
    print()
    
    # Access config from different part of application
    config2 = AppConfig()
    print(f"\nconfig1 is config2: {config1 is config2}")  # True
    print(f"App name from config2: {config2.get('app_name')}")
    print(f"Debug mode: {config2.get('debug')}")
    print()
    
    print("-" * 70)
    print()
    
    # Example 4: Module-level Singleton
    print("Example 4: Cache Manager (Module-level Singleton)\n")
    
    # Using the module-level singleton
    cache_manager.set("user_123", {"name": "John", "email": "john@example.com"})
    cache_manager.set("session_abc", {"token": "xyz789", "expires": 3600})
    print()
    
    # Access from anywhere by importing cache_manager
    user_data = cache_manager.get("user_123")
    print(f"Retrieved user data: {user_data}")
    print()
    
    print("-" * 70)
    print()
    
    # Example 5: Thread safety demonstration
    print("Example 5: Thread Safety\n")
    
    def create_db_connection(thread_id: int):
        """Create database connection from multiple threads."""
        db = DatabaseConnection()
        print(f"Thread {thread_id} got instance: {id(db)}")
    
    # Create multiple threads
    threads = []
    for i in range(5):
        thread = threading.Thread(target=create_db_connection, args=(i,))
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    print("\nAll threads got the same instance!")
    print()
    
    print("=" * 70)


# Benefits and Drawbacks:
"""
✅ BENEFITS:
1. Controlled access: Only one instance exists
2. Reduced memory: No duplicate instances
3. Global access: Available throughout application
4. Lazy initialization: Created only when needed
5. Thread-safe: When implemented correctly

❌ DRAWBACKS:
1. Global state: Can make testing difficult
2. Hidden dependencies: Not obvious from function signatures
3. Tight coupling: Hard to substitute implementations
4. Thread safety overhead: Locks can impact performance
5. Anti-pattern: Often considered a code smell in modern design

💡 WHEN TO USE:
- Database connection pools
- Configuration managers
- Logging systems
- Cache managers
- Hardware interface (printer, etc.)
- Resource managers

⚠️ ALTERNATIVES TO CONSIDER:
1. Dependency injection: Pass instances as parameters
2. Service locator: Registry of services
3. Module-level instances: Use Python's module singleton nature
4. Context managers: For scoped singletons

🎯 PYTHON-SPECIFIC NOTES:
- Modules are natural singletons
- Use __new__ for simple cases
- Use metaclass for advanced control
- Decorator approach is most Pythonic
- Consider thread safety in multi-threaded apps

🔒 THREAD SAFETY:
All implementations above use locks for thread safety.
The double-checked locking pattern minimizes lock overhead.
"""


if __name__ == "__main__":
    demonstrate_singleton_pattern()