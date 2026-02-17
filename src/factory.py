"""
FACTORY PATTERN - Creational Design Pattern

Intent:
    Define an interface for creating objects, but let subclasses decide which
    class to instantiate. Factory Method lets a class defer instantiation to
    subclasses.

Problem it solves:
    - You need to create objects but don't want to specify their exact classes
    - You want to centralize object creation logic
    - You want to make code more flexible and extensible

Real-world analogy:
    Think of a pizza restaurant. When you order a pizza, you don't tell the
    chef exactly how to make it. You just say "I want a Margherita pizza" and
    the factory (kitchen) creates the right type of pizza for you.

When to use:
    - When you don't know beforehand the exact types of objects you need to create
    - When you want to provide a library of products without exposing implementation
    - When you want to delegate object creation to specialized classes
"""

from abc import ABC, abstractmethod
from enum import Enum
from typing import Protocol


# Step 1: Define the product interface
# This is what all our notifications will implement
class Notification(ABC):
    """
    Abstract base class for all notification types.
    This defines the common interface that all concrete notifications must implement.
    """
    
    @abstractmethod
    def send(self, message: str, recipient: str) -> None:
        """
        Send a notification to a recipient.
        
        Args:
            message: The message content to send
            recipient: Who should receive the notification
        """
        pass


# Step 2: Create concrete products (different types of notifications)
class EmailNotification(Notification):
    """Concrete implementation for email notifications."""
    
    def send(self, message: str, recipient: str) -> None:
        """Send an email notification."""
        print(f"📧 Sending EMAIL to {recipient}")
        print(f"   Subject: Notification")
        print(f"   Message: {message}")
        print(f"   ✓ Email sent successfully!")


class SMSNotification(Notification):
    """Concrete implementation for SMS notifications."""
    
    def send(self, message: str, recipient: str) -> None:
        """Send an SMS notification."""
        print(f"📱 Sending SMS to {recipient}")
        print(f"   Message: {message}")
        print(f"   ✓ SMS sent successfully!")


class PushNotification(Notification):
    """Concrete implementation for push notifications."""
    
    def send(self, message: str, recipient: str) -> None:
        """Send a push notification."""
        print(f"🔔 Sending PUSH notification to {recipient}")
        print(f"   Message: {message}")
        print(f"   ✓ Push notification sent successfully!")


class SlackNotification(Notification):
    """Concrete implementation for Slack notifications."""
    
    def send(self, message: str, recipient: str) -> None:
        """Send a Slack notification."""
        print(f"💬 Sending SLACK message to {recipient}")
        print(f"   Message: {message}")
        print(f"   ✓ Slack message sent successfully!")


# Step 3: Define notification types (makes it easier to request specific types)
class NotificationType(Enum):
    """Enumeration of available notification types."""
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"
    SLACK = "slack"


# Step 4: Create the Factory
class NotificationFactory:
    """
    Factory class that creates notification objects.
    
    This centralizes the creation logic and allows adding new notification
    types without changing the client code.
    """
    
    def create_notification(self, notification_type: NotificationType) -> Notification:
        """
        Factory method that creates and returns the appropriate notification object.
        
        Args:
            notification_type: The type of notification to create
            
        Returns:
            A concrete Notification object
            
        Raises:
            ValueError: If the notification type is not supported
        """
        # Mapping of notification types to their concrete classes
        notification_map = {
            NotificationType.EMAIL: EmailNotification,
            NotificationType.SMS: SMSNotification,
            NotificationType.PUSH: PushNotification,
            NotificationType.SLACK: SlackNotification,
        }
        
        notification_class = notification_map.get(notification_type)
        
        if notification_class is None:
            raise ValueError(f"Unknown notification type: {notification_type}")
        
        return notification_class()


# Alternative implementation: Using class methods as factories
class NotificationService:
    """
    Alternative factory implementation using class methods.
    This approach can be useful when the factory logic is simple.
    """
    
    @staticmethod
    def create_email() -> EmailNotification:
        """Factory method for creating email notifications."""
        return EmailNotification()
    
    @staticmethod
    def create_sms() -> SMSNotification:
        """Factory method for creating SMS notifications."""
        return SMSNotification()
    
    @staticmethod
    def create_push() -> PushNotification:
        """Factory method for creating push notifications."""
        return PushNotification()


# Example usage
def demonstrate_factory_pattern():
    """Demonstrate the factory pattern with practical examples."""
    
    print("=" * 70)
    print("FACTORY PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Using the factory to create different notifications
    factory = NotificationFactory()
    
    print("Example 1: Sending different types of notifications\n")
    
    # Create and send email notification
    email = factory.create_notification(NotificationType.EMAIL)
    email.send("Your order has been confirmed!", "customer@example.com")
    print()
    
    # Create and send SMS notification
    sms = factory.create_notification(NotificationType.SMS)
    sms.send("Your OTP is: 123456", "+1234567890")
    print()
    
    # Create and send push notification
    push = factory.create_notification(NotificationType.PUSH)
    push.send("New message from John", "user_id_123")
    print()
    
    # Create and send Slack notification
    slack = factory.create_notification(NotificationType.SLACK)
    slack.send("Deployment completed successfully! 🚀", "#engineering")
    print()
    
    print("-" * 70)
    print("\nExample 2: Using factory in a real-world scenario\n")
    
    # Simulating a user preference system
    user_preferences = {
        "user_1": NotificationType.EMAIL,
        "user_2": NotificationType.SMS,
        "user_3": NotificationType.PUSH,
    }
    
    message = "Your package has been delivered!"
    
    for user_id, preferred_type in user_preferences.items():
        print(f"Sending to {user_id} (preference: {preferred_type.value}):")
        notification = factory.create_notification(preferred_type)
        notification.send(message, user_id)
        print()
    
    print("=" * 70)


# Benefits of Factory Pattern:
"""
✅ BENEFITS:
1. Single Responsibility: Object creation is separated from business logic
2. Open/Closed Principle: Easy to add new types without modifying existing code
3. Flexibility: Client code doesn't need to know concrete classes
4. Code Reusability: Centralized creation logic
5. Loose Coupling: Reduces dependencies between client and concrete classes

❌ DRAWBACKS:
1. Can introduce additional complexity with many classes
2. May be overkill for simple object creation

💡 WHEN TO USE:
- When you have multiple variants of a product
- When object creation logic is complex
- When you want to hide implementation details from clients
- When you need to centralize object creation
"""


if __name__ == "__main__":
    demonstrate_factory_pattern()