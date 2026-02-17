"""
OBSERVER PATTERN - Behavioral Design Pattern

Intent:
    Define a one-to-many dependency between objects so that when one object
    changes state, all its dependents are notified and updated automatically.

Problem it solves:
    - Need to notify multiple objects when something changes
    - Want loose coupling between objects
    - Avoid polling for changes

Real-world analogy:
    Think of a newspaper subscription. The publisher (subject) publishes news,
    and all subscribers (observers) automatically receive updates. Subscribers
    can join or leave at any time, and the publisher doesn't need to know
    who they are - it just sends updates to all current subscribers.

When to use:
    - Event handling systems
    - MVC architecture (Model-View)
    - Publish-subscribe systems
    - Real-time data updates
    - Reactive programming

Also known as: Publish-Subscribe, Event-Listener
"""

from abc import ABC, abstractmethod
from typing import List, Protocol
from datetime import datetime


# Step 1: Define the Observer interface
class Observer(ABC):
    """
    Observer interface that all concrete observers must implement.
    
    Observers are notified when the subject's state changes.
    """
    
    @abstractmethod
    def update(self, subject: 'Subject') -> None:
        """
        Receive update from subject.
        
        Args:
            subject: The subject that triggered the update
        """
        pass


# Step 2: Define the Subject interface
class Subject(ABC):
    """
    Subject interface that maintains a list of observers.
    
    Subjects notify all registered observers when their state changes.
    """
    
    @abstractmethod
    def attach(self, observer: Observer) -> None:
        """
        Attach an observer to the subject.
        
        Args:
            observer: Observer to attach
        """
        pass
    
    @abstractmethod
    def detach(self, observer: Observer) -> None:
        """
        Detach an observer from the subject.
        
        Args:
            observer: Observer to detach
        """
        pass
    
    @abstractmethod
    def notify(self) -> None:
        """Notify all observers about an event."""
        pass


# Step 3: Concrete Subject - Weather Station
class WeatherStation(Subject):
    """
    Concrete subject that represents a weather station.
    
    Maintains weather data and notifies observers when data changes.
    """
    
    def __init__(self):
        """Initialize the weather station."""
        self._observers: List[Observer] = []
        self._temperature: float = 0.0
        self._humidity: float = 0.0
        self._conditions: str = "Unknown"
    
    def attach(self, observer: Observer) -> None:
        """Attach an observer to receive weather updates."""
        if observer not in self._observers:
            self._observers.append(observer)
            print(f"✓ Observer attached: {observer.__class__.__name__}")
    
    def detach(self, observer: Observer) -> None:
        """Detach an observer to stop receiving updates."""
        if observer in self._observers:
            self._observers.remove(observer)
            print(f"✗ Observer detached: {observer.__class__.__name__}")
    
    def notify(self) -> None:
        """Notify all observers about weather update."""
        print(f"📡 Notifying {len(self._observers)} observers...")
        for observer in self._observers:
            observer.update(self)
    
    def set_weather(self, temperature: float, humidity: float, conditions: str) -> None:
        """
        Update weather data and notify observers.
        
        Args:
            temperature: Temperature in Celsius
            humidity: Humidity percentage
            conditions: Weather conditions (e.g., "Sunny", "Rainy")
        """
        self._temperature = temperature
        self._humidity = humidity
        self._conditions = conditions
        
        # Automatically notify observers when data changes
        self.notify()
    
    # Getters for weather data
    def get_temperature(self) -> float:
        """Get current temperature."""
        return self._temperature
    
    def get_humidity(self) -> float:
        """Get current humidity."""
        return self._humidity
    
    def get_conditions(self) -> str:
        """Get current weather conditions."""
        return self._conditions


# Step 4: Concrete Observers - Display devices
class PhoneDisplay(Observer):
    """
    Concrete observer that displays weather on a phone.
    """
    
    def __init__(self, name: str):
        """
        Initialize phone display.
        
        Args:
            name: Display identifier
        """
        self.name = name
    
    def update(self, subject: WeatherStation) -> None:
        """
        Update display with new weather data.
        
        Args:
            subject: Weather station with updated data
        """
        temp = subject.get_temperature()
        humidity = subject.get_humidity()
        conditions = subject.get_conditions()
        
        print(f"📱 {self.name}:")
        print(f"   {conditions} - {temp}°C")
        print(f"   Humidity: {humidity}%")


class WebDisplay(Observer):
    """
    Concrete observer that displays weather on a website.
    """
    
    def __init__(self, url: str):
        """
        Initialize web display.
        
        Args:
            url: Website URL
        """
        self.url = url
    
    def update(self, subject: WeatherStation) -> None:
        """
        Update website with new weather data.
        
        Args:
            subject: Weather station with updated data
        """
        temp = subject.get_temperature()
        humidity = subject.get_humidity()
        conditions = subject.get_conditions()
        
        print(f"🌐 {self.url}:")
        print(f"   Current: {temp}°C, {conditions}")
        print(f"   Humidity: {humidity}%")
        print(f"   Last updated: {datetime.now().strftime('%H:%M:%S')}")


class TVDisplay(Observer):
    """
    Concrete observer that displays weather on TV.
    """
    
    def __init__(self, location: str):
        """
        Initialize TV display.
        
        Args:
            location: TV location
        """
        self.location = location
    
    def update(self, subject: WeatherStation) -> None:
        """
        Update TV display with new weather data.
        
        Args:
            subject: Weather station with updated data
        """
        temp = subject.get_temperature()
        conditions = subject.get_conditions()
        
        print(f"📺 {self.location}:")
        print(f"   ╔════════════════════════╗")
        print(f"   ║  Weather: {conditions:10s} ║")
        print(f"   ║  Temp: {temp:6.1f}°C       ║")
        print(f"   ╚════════════════════════╝")


# Advanced Example: Stock Market System
class Stock(Subject):
    """
    Concrete subject representing a stock.
    
    Notifies investors when stock price changes.
    """
    
    def __init__(self, symbol: str, price: float):
        """
        Initialize stock.
        
        Args:
            symbol: Stock symbol (e.g., "AAPL")
            price: Initial price
        """
        self._observers: List[Observer] = []
        self.symbol = symbol
        self._price = price
    
    def attach(self, observer: Observer) -> None:
        """Attach an investor to receive stock updates."""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer: Observer) -> None:
        """Detach an investor from stock updates."""
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self) -> None:
        """Notify all investors about price change."""
        for observer in self._observers:
            observer.update(self)
    
    def set_price(self, price: float) -> None:
        """
        Update stock price and notify investors.
        
        Args:
            price: New stock price
        """
        old_price = self._price
        self._price = price
        change = ((price - old_price) / old_price) * 100
        
        print(f"\n💹 {self.symbol}: ${old_price:.2f} → ${price:.2f} ({change:+.2f}%)")
        self.notify()
    
    def get_price(self) -> float:
        """Get current stock price."""
        return self._price


class Investor(Observer):
    """
    Concrete observer representing an investor.
    """
    
    def __init__(self, name: str, buy_threshold: float, sell_threshold: float):
        """
        Initialize investor.
        
        Args:
            name: Investor name
            buy_threshold: Price below which to buy
            sell_threshold: Price above which to sell
        """
        self.name = name
        self.buy_threshold = buy_threshold
        self.sell_threshold = sell_threshold
    
    def update(self, subject: Stock) -> None:
        """
        React to stock price change.
        
        Args:
            subject: Stock with updated price
        """
        price = subject.get_price()
        
        if price < self.buy_threshold:
            print(f"   👤 {self.name}: BUY signal at ${price:.2f}! 📈")
        elif price > self.sell_threshold:
            print(f"   👤 {self.name}: SELL signal at ${price:.2f}! 📉")
        else:
            print(f"   👤 {self.name}: HOLD at ${price:.2f} ⏸️")


# Example usage
def demonstrate_observer_pattern():
    """Demonstrate the observer pattern with practical examples."""
    
    print("=" * 70)
    print("OBSERVER PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Weather Station
    print("Example 1: Weather Station System\n")
    
    # Create subject
    weather_station = WeatherStation()
    
    # Create observers
    phone = PhoneDisplay("John's iPhone")
    website = WebDisplay("weather.com")
    tv = TVDisplay("Living Room Smart TV")
    
    # Subscribe observers
    weather_station.attach(phone)
    weather_station.attach(website)
    weather_station.attach(tv)
    print()
    
    # Update weather - all observers get notified
    print("🌤️  Weather Update #1:")
    weather_station.set_weather(25.5, 60, "Sunny")
    print()
    
    print("-" * 70)
    print()
    
    # Unsubscribe one observer
    weather_station.detach(website)
    print()
    
    # Update again - only remaining observers get notified
    print("🌧️  Weather Update #2:")
    weather_station.set_weather(18.0, 85, "Rainy")
    print()
    
    print("-" * 70)
    print()
    
    # Example 2: Stock Market System
    print("Example 2: Stock Market Trading System\n")
    
    # Create stock
    apple_stock = Stock("AAPL", 150.00)
    
    # Create investors with different strategies
    investor1 = Investor("Alice", buy_threshold=145.00, sell_threshold=160.00)
    investor2 = Investor("Bob", buy_threshold=140.00, sell_threshold=155.00)
    investor3 = Investor("Charlie", buy_threshold=148.00, sell_threshold=165.00)
    
    # Subscribe investors
    apple_stock.attach(investor1)
    apple_stock.attach(investor2)
    apple_stock.attach(investor3)
    
    # Simulate price changes
    apple_stock.set_price(148.50)  # Slight decrease
    apple_stock.set_price(142.00)  # Significant drop - buy signals
    apple_stock.set_price(161.00)  # High price - sell signals
    apple_stock.set_price(152.00)  # Back to normal - hold
    
    print()
    print("=" * 70)


# Benefits and Drawbacks:
"""
✅ BENEFITS:
1. Loose coupling: Subject doesn't know concrete observer classes
2. Dynamic relationships: Add/remove observers at runtime
3. Broadcast communication: One-to-many relationship
4. Open/Closed Principle: Add new observers without modifying subject
5. Supports event-driven architecture

❌ DRAWBACKS:
1. Memory leaks: If observers aren't properly detached
2. Unexpected updates: Observers notified in arbitrary order
3. Performance: Many observers can slow down notifications
4. Debugging: Harder to track update chains
5. Update overhead: Every change triggers all observers

💡 WHEN TO USE:
- UI event handling (button clicks, etc.)
- Model-View synchronization (MVC pattern)
- Real-time data feeds (stock prices, chat, etc.)
- Notification systems
- Reactive programming
- Event-driven architectures

🎯 IMPLEMENTATION PATTERNS:
1. Push model: Subject sends detailed data to observers
2. Pull model: Subject notifies, observers pull needed data
3. Hybrid: Combination of push and pull

⚠️ COMMON PITFALLS:
1. Forgetting to detach observers (memory leaks)
2. Notifying observers too frequently
3. Making observers dependent on each other
4. Not handling observer failures
5. Creating circular dependencies

🔧 PYTHON-SPECIFIC TIPS:
- Use weak references to prevent memory leaks
- Consider using @property decorators for auto-notification
- Python's built-in signals/slots libraries available
- Can use decorators to auto-register observers

🌟 REAL-WORLD USES:
- Django signals
- JavaScript event listeners
- RxJS (Reactive Extensions)
- Vue.js reactivity system
- Database triggers
"""


if __name__ == "__main__":
    demonstrate_observer_pattern()