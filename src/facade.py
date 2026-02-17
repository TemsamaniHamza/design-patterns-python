"""
FACADE PATTERN - Structural Design Pattern

Intent:
    Provide a unified, simplified interface to a set of interfaces in a subsystem.
    Facade defines a higher-level interface that makes the subsystem easier to use.

Problem it solves:
    - Complex subsystems with many classes and dependencies
    - Need to reduce coupling between subsystems
    - Want to provide simple interface for common tasks

Real-world analogy:
    Think of starting your car. Behind the scenes, many complex systems activate:
    - Fuel injection system
    - Ignition system
    - Electrical system
    - Computer systems
    
    But you just turn the key (or push a button). The car's interface is a
    facade that hides all this complexity and provides a simple "start" operation.

When to use:
    - Simplifying complex libraries or frameworks
    - Providing entry point to layered software
    - Reducing dependencies on complex subsystems
    - Wrapping poorly designed APIs

Similar to Adapter but: Adapter makes incompatible interfaces compatible,
Facade simplifies a complex interface.
"""

from typing import Optional


# ============================================================================
# Example 1: Home Theater System
# ============================================================================

# Complex subsystem components
class Amplifier:
    """Audio amplifier subsystem."""
    
    def __init__(self, description: str):
        self.description = description
        self._on = False
    
    def on(self) -> None:
        """Turn amplifier on."""
        self._on = True
        print(f"   🔊 {self.description} is ON")
    
    def off(self) -> None:
        """Turn amplifier off."""
        self._on = False
        print(f"   🔇 {self.description} is OFF")
    
    def set_volume(self, level: int) -> None:
        """
        Set volume level.
        
        Args:
            level: Volume level (0-100)
        """
        print(f"   🔊 {self.description} volume set to {level}")
    
    def set_surround_sound(self) -> None:
        """Enable surround sound."""
        print(f"   🔊 {self.description} surround sound enabled")


class DVDPlayer:
    """DVD player subsystem."""
    
    def __init__(self, description: str):
        self.description = description
        self.current_movie: Optional[str] = None
    
    def on(self) -> None:
        """Turn DVD player on."""
        print(f"   📀 {self.description} is ON")
    
    def off(self) -> None:
        """Turn DVD player off."""
        print(f"   📀 {self.description} is OFF")
    
    def play(self, movie: str) -> None:
        """
        Play movie.
        
        Args:
            movie: Movie name
        """
        self.current_movie = movie
        print(f"   ▶️  {self.description} playing '{movie}'")
    
    def stop(self) -> None:
        """Stop playback."""
        print(f"   ⏹️  {self.description} stopped")
        self.current_movie = None
    
    def eject(self) -> None:
        """Eject disc."""
        print(f"   ⏏️  {self.description} ejecting disc")


class Projector:
    """Projector subsystem."""
    
    def __init__(self, description: str):
        self.description = description
    
    def on(self) -> None:
        """Turn projector on."""
        print(f"   📽️  {self.description} is ON")
    
    def off(self) -> None:
        """Turn projector off."""
        print(f"   📽️  {self.description} is OFF")
    
    def wide_screen_mode(self) -> None:
        """Set to widescreen mode."""
        print(f"   📽️  {self.description} set to widescreen mode")


class Lights:
    """Smart lights subsystem."""
    
    def __init__(self, description: str):
        self.description = description
    
    def dim(self, level: int) -> None:
        """
        Dim lights.
        
        Args:
            level: Light level (0-100)
        """
        print(f"   💡 {self.description} dimmed to {level}%")
    
    def on(self) -> None:
        """Turn lights on."""
        print(f"   💡 {self.description} ON at 100%")


class Screen:
    """Projection screen subsystem."""
    
    def __init__(self, description: str):
        self.description = description
    
    def down(self) -> None:
        """Lower screen."""
        print(f"   🎬 {self.description} lowering")
    
    def up(self) -> None:
        """Raise screen."""
        print(f"   🎬 {self.description} raising")


class StreamingService:
    """Streaming service subsystem."""
    
    def __init__(self, name: str):
        self.name = name
    
    def connect(self) -> None:
        """Connect to service."""
        print(f"   📺 Connecting to {self.name}")
    
    def disconnect(self) -> None:
        """Disconnect from service."""
        print(f"   📺 Disconnecting from {self.name}")
    
    def play(self, content: str) -> None:
        """
        Play content.
        
        Args:
            content: Content to play
        """
        print(f"   ▶️  Playing '{content}' on {self.name}")
    
    def stop(self) -> None:
        """Stop playback."""
        print(f"   ⏹️  Stopped {self.name} playback")


# The Facade
class HomeTheaterFacade:
    """
    Simplified interface to the home theater system.
    
    This facade hides the complexity of coordinating multiple subsystems
    and provides simple methods for common operations.
    """
    
    def __init__(self):
        """Initialize all subsystems."""
        # Create all subsystem components
        self.amplifier = Amplifier("Denon Amplifier")
        self.dvd_player = DVDPlayer("Samsung DVD Player")
        self.projector = Projector("Epson Projector")
        self.lights = Lights("Living Room Lights")
        self.screen = Screen("Motorized Screen")
        self.netflix = StreamingService("Netflix")
        self.spotify = StreamingService("Spotify")
    
    def watch_movie(self, movie: str) -> None:
        """
        Set up everything needed to watch a movie.
        
        This single method handles all the complex steps of:
        - Preparing the room
        - Starting all devices
        - Configuring settings
        
        Args:
            movie: Movie to watch
        """
        print("🎬 Setting up for movie watching...\n")
        
        # Prepare the room
        self.lights.dim(10)
        self.screen.down()
        
        # Set up devices
        self.projector.on()
        self.projector.wide_screen_mode()
        
        self.amplifier.on()
        self.amplifier.set_volume(50)
        self.amplifier.set_surround_sound()
        
        self.dvd_player.on()
        self.dvd_player.play(movie)
        
        print(f"\n🍿 Enjoy your movie: '{movie}'!")
    
    def end_movie(self) -> None:
        """Turn off everything after movie ends."""
        print("🎬 Shutting down home theater...\n")
        
        self.dvd_player.stop()
        self.dvd_player.eject()
        self.dvd_player.off()
        
        self.amplifier.off()
        self.projector.off()
        
        self.screen.up()
        self.lights.on()
        
        print("\n✅ Home theater shut down complete")
    
    def watch_netflix(self, show: str) -> None:
        """
        Set up for watching Netflix.
        
        Args:
            show: Show to watch
        """
        print("📺 Setting up for Netflix...\n")
        
        self.lights.dim(20)
        self.screen.down()
        
        self.projector.on()
        self.projector.wide_screen_mode()
        
        self.amplifier.on()
        self.amplifier.set_volume(40)
        
        self.netflix.connect()
        self.netflix.play(show)
        
        print(f"\n🍿 Enjoy '{show}' on Netflix!")
    
    def listen_to_music(self, playlist: str) -> None:
        """
        Set up for listening to music.
        
        Args:
            playlist: Playlist to play
        """
        print("🎵 Setting up for music...\n")
        
        self.lights.dim(40)
        
        self.amplifier.on()
        self.amplifier.set_volume(30)
        
        self.spotify.connect()
        self.spotify.play(playlist)
        
        print(f"\n🎶 Enjoy your music: '{playlist}'!")
    
    def end_music(self) -> None:
        """Stop music and turn off audio system."""
        print("🎵 Stopping music...\n")
        
        self.spotify.stop()
        self.spotify.disconnect()
        
        self.amplifier.off()
        self.lights.on()
        
        print("\n✅ Music session ended")


# ============================================================================
# Example 2: Computer Startup Facade
# ============================================================================

# Complex subsystems
class CPU:
    """CPU subsystem."""
    
    def freeze(self) -> None:
        """Halt CPU."""
        print("   ⏸️  CPU frozen")
    
    def jump(self, position: int) -> None:
        """Jump to position."""
        print(f"   🏃 CPU jumping to position {position}")
    
    def execute(self) -> None:
        """Execute instructions."""
        print("   ⚙️  CPU executing instructions")


class Memory:
    """Memory subsystem."""
    
    def load(self, position: int, data: bytes) -> None:
        """Load data into memory."""
        print(f"   💾 Loading data at position {position}")


class HardDrive:
    """Hard drive subsystem."""
    
    def read(self, sector: int, size: int) -> bytes:
        """Read from hard drive."""
        print(f"   💿 Reading sector {sector} ({size} bytes)")
        return b"boot_data"


# Facade for computer startup
class ComputerFacade:
    """
    Simplified interface for computer operations.
    
    Hides the complexity of coordinating CPU, memory, and hard drive.
    """
    
    def __init__(self):
        """Initialize computer components."""
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()
    
    def start(self) -> None:
        """
        Start the computer.
        
        This simple method coordinates all the complex boot sequence steps.
        """
        print("💻 Starting computer...\n")
        
        self.cpu.freeze()
        
        boot_data = self.hard_drive.read(sector=0, size=1024)
        self.memory.load(position=0, data=boot_data)
        
        self.cpu.jump(position=0)
        self.cpu.execute()
        
        print("\n✅ Computer started successfully!")


# ============================================================================
# Example 3: Order Processing Facade
# ============================================================================

class InventorySystem:
    """Inventory management subsystem."""
    
    def check_stock(self, product_id: str) -> bool:
        """Check if product is in stock."""
        print(f"   📦 Checking stock for product {product_id}")
        return True
    
    def reserve_stock(self, product_id: str, quantity: int) -> None:
        """Reserve stock."""
        print(f"   📦 Reserved {quantity}x {product_id}")


class PaymentSystem:
    """Payment processing subsystem."""
    
    def process_payment(self, amount: float, method: str) -> bool:
        """Process payment."""
        print(f"   💳 Processing ${amount:.2f} via {method}")
        return True


class ShippingSystem:
    """Shipping subsystem."""
    
    def calculate_shipping(self, address: str) -> float:
        """Calculate shipping cost."""
        print(f"   🚚 Calculating shipping to {address}")
        return 9.99
    
    def create_shipment(self, product_id: str, address: str) -> str:
        """Create shipment."""
        print(f"   🚚 Creating shipment for {product_id} to {address}")
        return "SHIP123456"


class NotificationSystem:
    """Notification subsystem."""
    
    def send_order_confirmation(self, email: str, order_id: str) -> None:
        """Send order confirmation."""
        print(f"   📧 Sending confirmation to {email} (Order: {order_id})")


# Facade for order processing
class OrderFacade:
    """
    Simplified interface for placing orders.
    
    Coordinates inventory, payment, shipping, and notifications.
    """
    
    def __init__(self):
        """Initialize all order-related subsystems."""
        self.inventory = InventorySystem()
        self.payment = PaymentSystem()
        self.shipping = ShippingSystem()
        self.notification = NotificationSystem()
    
    def place_order(
        self,
        product_id: str,
        quantity: int,
        customer_email: str,
        shipping_address: str,
        payment_method: str
    ) -> bool:
        """
        Place an order with a single method call.
        
        Internally handles all complex subsystem coordination.
        
        Args:
            product_id: Product identifier
            quantity: Quantity to order
            customer_email: Customer email
            shipping_address: Shipping address
            payment_method: Payment method
            
        Returns:
            True if order placed successfully
        """
        print("🛒 Processing order...\n")
        
        # Check stock
        if not self.inventory.check_stock(product_id):
            print("❌ Product out of stock!")
            return False
        
        # Calculate costs
        product_price = 99.99  # Simplified
        shipping_cost = self.shipping.calculate_shipping(shipping_address)
        total = (product_price * quantity) + shipping_cost
        
        print(f"\n   Total: ${total:.2f}\n")
        
        # Process payment
        if not self.payment.process_payment(total, payment_method):
            print("❌ Payment failed!")
            return False
        
        # Reserve stock
        self.inventory.reserve_stock(product_id, quantity)
        
        # Create shipment
        tracking_number = self.shipping.create_shipment(product_id, shipping_address)
        
        # Send confirmation
        order_id = f"ORD{tracking_number}"
        self.notification.send_order_confirmation(customer_email, order_id)
        
        print(f"\n✅ Order placed successfully!")
        print(f"   Order ID: {order_id}")
        print(f"   Tracking: {tracking_number}")
        
        return True


# Example usage
def demonstrate_facade_pattern():
    """Demonstrate the facade pattern with practical examples."""
    
    print("=" * 70)
    print("FACADE PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Home Theater
    print("Example 1: Home Theater System\n")
    
    home_theater = HomeTheaterFacade()
    
    # Watch a movie - simple interface hides complexity
    home_theater.watch_movie("The Matrix")
    
    print("\n" + "-" * 70 + "\n")
    
    # End movie
    home_theater.end_movie()
    
    print("\n" + "-" * 70 + "\n")
    
    # Listen to music
    home_theater.listen_to_music("Chill Vibes Playlist")
    
    print("\n" + "-" * 70 + "\n")
    
    home_theater.end_music()
    
    print("\n" + "=" * 70 + "\n")
    
    # Example 2: Computer Startup
    print("Example 2: Computer Startup\n")
    
    computer = ComputerFacade()
    computer.start()
    
    print("\n" + "=" * 70 + "\n")
    
    # Example 3: Order Processing
    print("Example 3: E-commerce Order Processing\n")
    
    order_system = OrderFacade()
    
    order_system.place_order(
        product_id="LAPTOP-001",
        quantity=1,
        customer_email="john@example.com",
        shipping_address="123 Main St, New York, NY",
        payment_method="Credit Card"
    )
    
    print("\n" + "=" * 70)


# Benefits and Drawbacks:
"""
✅ BENEFITS:
1. Simplicity: Provides simple interface to complex subsystems
2. Decoupling: Shields clients from subsystem components
3. Layering: Helps define entry points to subsystem layers
4. Flexibility: Subsystems can change without affecting clients
5. Easier Testing: Can test facade instead of complex subsystems
6. Better Organization: Groups related operations together

❌ DRAWBACKS:
1. God Object Risk: Facade can become too large
2. Limited Access: May not expose all subsystem functionality
3. Additional Layer: Adds another level of indirection
4. Maintenance: Need to update facade when subsystems change

💡 WHEN TO USE:
- Working with complex libraries or APIs
- Want to reduce dependencies on subsystems
- Need to layer your application
- Providing simple interface for common tasks
- Wrapping poorly designed legacy systems

🎯 FACADE vs SIMILAR PATTERNS:

Facade vs Adapter:
- Facade: Simplifies complex interface
- Adapter: Makes incompatible interfaces compatible
- Facade works with multiple classes, Adapter usually one

Facade vs Mediator:
- Facade: Unidirectional (client to subsystem)
- Mediator: Bidirectional (components communicate through it)
- Facade simplifies, Mediator coordinates

Facade vs Proxy:
- Facade: Simplifies and may add functionality
- Proxy: Same interface, controls access
- Facade changes interface level, Proxy doesn't

🔧 IMPLEMENTATION TIPS:

1. Keep Facade Simple:
   - Don't add business logic
   - Just coordinate subsystems
   - One-liner methods are fine

2. Multiple Facades:
   - Can create different facades for different needs
   - Example: AdminFacade, UserFacade
   - Each exposes different operations

3. Optional Direct Access:
   - Facade doesn't prevent direct subsystem access
   - Advanced users can bypass facade
   - Facade is convenience, not restriction

4. Facade Pattern Levels:
   class LowLevelFacade:
       # Groups low-level operations
       pass
   
   class HighLevelFacade:
       # Uses LowLevelFacade
       # Provides even simpler interface
       pass

🐍 PYTHON-SPECIFIC NOTES:
- Can use __init__ to set up all subsystems
- Can use @property for lazy initialization
- Can use context managers for setup/teardown:
  
  with HomeTheaterFacade() as theater:
      theater.watch_movie("Movie")
  # Automatic cleanup

🌟 REAL-WORLD EXAMPLES:
- jQuery (facade over complex DOM API)
- Spring Framework facades
- Database connection pools
- Compiler interfaces (javac facade)
- Graphics libraries (OpenGL facades)
- Operating system APIs
- Web frameworks (Django, Flask)

🔍 COMMON USE CASES:
1. Library Simplification:
   - Complex libraries → Simple API
   - Example: Database ORM facades

2. Legacy System Integration:
   - Old system → Modern interface
   - Hide legacy complexity

3. Microservices:
   - Multiple services → Single endpoint
   - API Gateway pattern

4. SDK Development:
   - Low-level API → High-level SDK
   - Example: AWS SDK

⚠️ ANTI-PATTERNS TO AVOID:
1. Bloated Facade:
   - Don't make facade do everything
   - Split into multiple facades if needed

2. Business Logic in Facade:
   - Facade should coordinate, not decide
   - Keep business logic in domain layer

3. Tight Coupling:
   - Don't make facade dependent on client
   - Facade should be reusable

4. Exposing Subsystems:
   - Don't return subsystem objects
   - Return simple types or DTOs

🎯 BEST PRACTICES:
1. One facade per subsystem/domain
2. Keep methods simple and focused
3. Document which subsystems are used
4. Consider versioning for public facades
5. Make facades stateless when possible
6. Provide both detailed and simple operations
7. Use dependency injection for subsystems
8. Consider async operations for I/O-heavy facades
"""


if __name__ == "__main__":
    demonstrate_facade_pattern()