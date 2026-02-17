"""
Main entry point demonstrating all design patterns.

This file runs examples of all implemented design patterns to show
their usage in a real-world context.
"""


def print_separator(title: str) -> None:
    """Print a formatted separator for visual clarity."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def run_factory_pattern():
    """Demonstrate the Factory Pattern."""
    from factory import NotificationFactory, NotificationType
    
    print_separator("FACTORY PATTERN")
    
    # Create different types of notifications without knowing their concrete classes
    factory = NotificationFactory()
    
    email = factory.create_notification(NotificationType.EMAIL)
    email.send("Welcome!", "john@example.com")
    
    sms = factory.create_notification(NotificationType.SMS)
    sms.send("Your code is 1234", "+1234567890")
    
    push = factory.create_notification(NotificationType.PUSH)
    push.send("New message received", "user_123")


def run_builder_pattern():
    """Demonstrate the Builder Pattern."""
    from builder import ComputerBuilder
    
    print_separator("BUILDER PATTERN")
    
    # Build a gaming computer step by step
    gaming_pc = (ComputerBuilder()
                 .set_cpu("Intel i9-13900K")
                 .set_gpu("NVIDIA RTX 4090")
                 .set_ram(32)
                 .set_storage(2000, "SSD")
                 .enable_rgb_lighting()
                 .build())
    
    print(gaming_pc)
    print()
    
    # Build a basic office computer
    office_pc = (ComputerBuilder()
                 .set_cpu("Intel i5-12400")
                 .set_ram(16)
                 .set_storage(500, "SSD")
                 .build())
    
    print(office_pc)


def run_singleton_pattern():
    """Demonstrate the Singleton Pattern."""
    from singleton import DatabaseConnection, AppConfig
    
    print_separator("SINGLETON PATTERN")
    
    # Get database connection instances
    db1 = DatabaseConnection.get_instance()
    db2 = DatabaseConnection.get_instance()
    
    # Both variables point to the same instance
    print(f"db1 is db2: {db1 is db2}")  # True
    print(f"Connection status: {db1.get_status()}")
    print()
    
    # Configuration example
    config = AppConfig.get_instance()
    config.set("app_name", "Design Patterns Demo")
    config.set("version", "1.0.0")
    
    # Getting config from anywhere in the app returns the same instance
    config2 = AppConfig.get_instance()
    print(f"App name from config2: {config2.get('app_name')}")
    print(f"config is config2: {config is config2}")  # True


def run_observer_pattern():
    """Demonstrate the Observer Pattern."""
    from observer import WeatherStation, PhoneDisplay, WebDisplay, TVDisplay
    
    print_separator("OBSERVER PATTERN")
    
    # Create the subject (weather station)
    weather_station = WeatherStation()
    
    # Create observers (displays)
    phone = PhoneDisplay("John's Phone")
    web = WebDisplay("Weather Website")
    tv = TVDisplay("Living Room TV")
    
    # Subscribe observers to the weather station
    weather_station.attach(phone)
    weather_station.attach(web)
    weather_station.attach(tv)
    
    # Update weather - all observers get notified
    print("🌤️  Updating weather to sunny and warm...\n")
    weather_station.set_weather(28.5, 65, "Sunny")
    
    print("\n" + "-" * 70 + "\n")
    
    # Remove one observer
    weather_station.detach(web)
    print("📱 Web display unsubscribed\n")
    
    # Update again - only remaining observers get notified
    print("🌧️  Updating weather to rainy and cool...\n")
    weather_station.set_weather(18.0, 85, "Rainy")


def run_iterator_pattern():
    """Demonstrate the Iterator Pattern."""
    from iterator import Playlist, BookCollection
    
    print_separator("ITERATOR PATTERN")
    
    # Music playlist example
    playlist = Playlist("My Favorites")
    playlist.add_song("Bohemian Rhapsody", "Queen")
    playlist.add_song("Stairway to Heaven", "Led Zeppelin")
    playlist.add_song("Hotel California", "Eagles")
    playlist.add_song("Imagine", "John Lennon")
    
    print(f"🎵 {playlist.name}\n")
    for song in playlist:
        print(f"   ♪ {song}")
    
    print("\n" + "-" * 70 + "\n")
    
    # Book collection example
    library = BookCollection()
    library.add_book("1984", "George Orwell", 1949)
    library.add_book("To Kill a Mockingbird", "Harper Lee", 1960)
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    
    print("📚 Library Collection\n")
    for book in library:
        print(f"   📖 {book}")


def run_strategy_pattern():
    """Demonstrate the Strategy Pattern."""
    from strategy import ShoppingCart, CreditCardPayment, PayPalPayment, CryptoPayment
    
    print_separator("STRATEGY PATTERN")
    
    # Create shopping cart
    cart = ShoppingCart()
    cart.add_item("Laptop", 999.99)
    cart.add_item("Mouse", 29.99)
    cart.add_item("Keyboard", 79.99)
    
    print("🛒 Shopping Cart:")
    for item, price in cart.items:
        print(f"   • {item}: ${price:.2f}")
    print(f"\n💰 Total: ${cart.calculate_total():.2f}\n")
    
    # Pay with credit card
    print("Paying with Credit Card:")
    credit_card = CreditCardPayment("1234-5678-9012-3456", "John Doe", "12/25", "123")
    cart.checkout(credit_card)
    
    print("\n" + "-" * 70 + "\n")
    
    # Pay with PayPal
    print("Paying with PayPal:")
    paypal = PayPalPayment("john@example.com", "secure_password")
    cart.checkout(paypal)
    
    print("\n" + "-" * 70 + "\n")
    
    # Pay with Cryptocurrency
    print("Paying with Cryptocurrency:")
    crypto = CryptoPayment("1A2B3C4D5E6F7G8H9I0J", "Bitcoin")
    cart.checkout(crypto)


def run_adapter_pattern():
    """Demonstrate the Adapter Pattern."""
    from adapter import (
        ModernAudioPlayer, MP3File, WAVFile, FLACFile,
        OldMusicSystem, OldMusicSystemAdapter
    )
    
    print_separator("ADAPTER PATTERN")
    
    # Modern audio player can play modern formats
    print("🎧 Modern Audio Player:\n")
    modern_player = ModernAudioPlayer()
    
    mp3 = MP3File("song.mp3")
    modern_player.play(mp3)
    
    wav = WAVFile("podcast.wav")
    modern_player.play(wav)
    
    print("\n" + "-" * 70 + "\n")
    
    # Old music system can only play cassette tapes
    # Use adapter to play modern formats on old system
    print("📻 Old Music System (with adapter):\n")
    old_system = OldMusicSystem()
    adapted_system = OldMusicSystemAdapter(old_system)
    
    flac = FLACFile("album.flac")
    adapted_system.play(flac)
    
    mp3_2 = MP3File("classic.mp3")
    adapted_system.play(mp3_2)


def run_facade_pattern():
    """Demonstrate the Facade Pattern."""
    from facade import HomeTheaterFacade
    
    print_separator("FACADE PATTERN")
    
    # Create home theater system
    home_theater = HomeTheaterFacade()
    
    # Watch a movie - facade handles all the complex subsystems
    print("🎬 Starting movie night...\n")
    home_theater.watch_movie("The Matrix")
    
    print("\n" + "-" * 70 + "\n")
    
    # End movie - facade handles cleanup
    print("🎬 Ending movie...\n")
    home_theater.end_movie()
    
    print("\n" + "-" * 70 + "\n")
    
    # Listen to music
    print("🎵 Starting music session...\n")
    home_theater.listen_to_music("Jazz Playlist")
    
    print("\n" + "-" * 70 + "\n")
    
    print("🎵 Ending music session...\n")
    home_theater.end_music()


def main():
    """Run all design pattern demonstrations."""
    print("\n")
    print("╔════════════════════════════════════════════════════════════════════╗")
    print("║                                                                    ║")
    print("║          🎨 DESIGN PATTERNS IN PYTHON - DEMONSTRATION 🎨          ║")
    print("║                                                                    ║")
    print("╚════════════════════════════════════════════════════════════════════╝")
    
    try:
        run_factory_pattern()
        run_builder_pattern()
        run_singleton_pattern()
        run_observer_pattern()
        run_iterator_pattern()
        run_strategy_pattern()
        run_adapter_pattern()
        run_facade_pattern()
        
        print("\n" + "=" * 70)
        print("  ✅ All design patterns demonstrated successfully!")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()