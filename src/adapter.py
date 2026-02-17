"""
ADAPTER PATTERN - Structural Design Pattern

Intent:
    Convert the interface of a class into another interface that clients expect.
    Adapter lets classes work together that couldn't otherwise because of
    incompatible interfaces.

Problem it solves:
    - Need to use an existing class with an incompatible interface
    - Want to reuse code that doesn't match your interface
    - Need to integrate third-party libraries or legacy code

Real-world analogy:
    Think of a power adapter when traveling abroad. Your US laptop charger
    (110V plug) won't fit European outlets (220V). The power adapter converts
    the interface, allowing your charger to work with European outlets.
    
    Another example: A memory card reader that adapts SD cards to USB.

When to use:
    - Working with third-party libraries
    - Integrating legacy code
    - Making incompatible interfaces compatible
    - Reusing existing classes

Also known as: Wrapper
"""

from abc import ABC, abstractmethod


# ============================================================================
# Example 1: Media Player Adapter
# ============================================================================

# Old interface that we want to adapt
class OldAudioPlayer:
    """
    Legacy audio player that only plays MP3 files.
    This is the "Adaptee" - the class we want to adapt.
    """
    
    def play_mp3(self, filename: str) -> None:
        """
        Play MP3 file.
        
        Args:
            filename: MP3 file to play
        """
        print(f"   🎵 Playing MP3: {filename}")


# New interface that we want to use
class MediaPlayer(ABC):
    """
    Modern media player interface.
    This is the "Target" interface that clients expect.
    """
    
    @abstractmethod
    def play(self, media_type: str, filename: str) -> None:
        """
        Play media file.
        
        Args:
            media_type: Type of media (mp3, mp4, vlc, etc.)
            filename: File to play
        """
        pass


# Advanced media players for different formats
class MP4Player:
    """Advanced player for MP4 files."""
    
    def play_mp4(self, filename: str) -> None:
        """Play MP4 file."""
        print(f"   🎬 Playing MP4 video: {filename}")


class VLCPlayer:
    """Advanced player for VLC files."""
    
    def play_vlc(self, filename: str) -> None:
        """Play VLC file."""
        print(f"   📹 Playing VLC video: {filename}")


# The Adapter
class MediaAdapter(MediaPlayer):
    """
    Adapter that makes advanced players compatible with MediaPlayer interface.
    
    This is the "Adapter" that converts the interface.
    """
    
    def __init__(self, media_type: str):
        """
        Initialize adapter for specific media type.
        
        Args:
            media_type: Type of media to handle
        """
        self.media_type = media_type
        
        if media_type == "mp4":
            self.advanced_player = MP4Player()
        elif media_type == "vlc":
            self.advanced_player = VLCPlayer()
        else:
            self.advanced_player = None
    
    def play(self, media_type: str, filename: str) -> None:
        """
        Play media using appropriate player.
        
        Args:
            media_type: Type of media
            filename: File to play
        """
        if media_type == "mp4":
            self.advanced_player.play_mp4(filename)
        elif media_type == "vlc":
            self.advanced_player.play_vlc(filename)


# Modern player that uses the adapter
class ModernAudioPlayer(MediaPlayer):
    """
    Modern audio player that can play multiple formats.
    Uses adapter to handle formats it doesn't support natively.
    """
    
    def play(self, media_type: str, filename: str) -> None:
        """
        Play media file.
        
        Args:
            media_type: Type of media
            filename: File to play
        """
        # Play MP3 natively
        if media_type == "mp3":
            print(f"   🎵 Playing MP3: {filename}")
        
        # Use adapter for other formats
        elif media_type in ["mp4", "vlc"]:
            adapter = MediaAdapter(media_type)
            adapter.play(media_type, filename)
        
        else:
            print(f"   ❌ Unsupported media type: {media_type}")


# ============================================================================
# Example 2: Music System Adapter (Different Approach)
# ============================================================================

# Modern audio file interface
class AudioFile(ABC):
    """Target interface for audio files."""
    
    @abstractmethod
    def play(self) -> None:
        """Play audio file."""
        pass


# Concrete modern audio files
class MP3File(AudioFile):
    """Modern MP3 file."""
    
    def __init__(self, filename: str):
        self.filename = filename
    
    def play(self) -> None:
        """Play MP3 file."""
        print(f"   🎵 Playing MP3: {self.filename}")


class WAVFile(AudioFile):
    """Modern WAV file."""
    
    def __init__(self, filename: str):
        self.filename = filename
    
    def play(self) -> None:
        """Play WAV file."""
        print(f"   🎵 Playing WAV: {self.filename}")


# Legacy system (Adaptee)
class CassetteTape:
    """
    Legacy cassette tape player.
    Uses old interface that doesn't match AudioFile.
    """
    
    def __init__(self, side: str, label: str):
        self.side = side
        self.label = label
    
    def insert_and_play(self) -> None:
        """Old method to play cassette."""
        print(f"   📼 Playing cassette: {self.label} (Side {self.side})")
        print(f"   ⏯️  *click* *whirrrr* 🎶")


# Adapter to make old system work with new interface
class CassetteAdapter(AudioFile):
    """
    Adapter that makes CassetteTape compatible with AudioFile interface.
    """
    
    def __init__(self, cassette: CassetteTape):
        """
        Initialize adapter with cassette tape.
        
        Args:
            cassette: Legacy cassette tape object
        """
        self.cassette = cassette
    
    def play(self) -> None:
        """Adapt the old interface to new interface."""
        print("   🔄 Converting cassette to digital...")
        self.cassette.insert_and_play()


# Old music system
class OldMusicSystem:
    """Legacy music system that only plays cassettes."""
    
    def play_cassette(self, cassette: CassetteTape) -> None:
        """
        Play cassette tape.
        
        Args:
            cassette: Cassette to play
        """
        cassette.insert_and_play()


# Adapter to make old system compatible with new files
class OldMusicSystemAdapter(AudioFile):
    """Adapter to play modern files on old system."""
    
    def __init__(self, old_system: OldMusicSystem):
        """
        Initialize with old system.
        
        Args:
            old_system: Legacy music system
        """
        self.old_system = old_system
        self.audio_file = None
    
    def play(self) -> None:
        """Convert modern file to cassette format."""
        if self.audio_file:
            # Simulate conversion
            print(f"   🔄 Converting {self.audio_file.__class__.__name__} to cassette...")
            
            # Create temporary cassette
            temp_cassette = CassetteTape("A", "Digital Transfer")
            self.old_system.play_cassette(temp_cassette)


# ============================================================================
# Example 3: FLAC File Adapter
# ============================================================================

class FLACFile:
    """
    Modern FLAC audio file (Adaptee).
    Has different interface than AudioFile.
    """
    
    def __init__(self, filename: str, bitrate: int = 1411):
        self.filename = filename
        self.bitrate = bitrate
    
    def play_flac(self) -> None:
        """Play FLAC file with specific method name."""
        print(f"   🎵 Playing FLAC: {self.filename} ({self.bitrate} kbps)")


class FLACAdapter(AudioFile):
    """Adapter to make FLAC compatible with AudioFile interface."""
    
    def __init__(self, flac_file: FLACFile):
        """
        Initialize with FLAC file.
        
        Args:
            flac_file: FLAC file to adapt
        """
        self.flac_file = flac_file
    
    def play(self) -> None:
        """Adapt FLAC's play_flac method to AudioFile's play method."""
        self.flac_file.play_flac()


# ============================================================================
# Example 4: Real-World API Adapter
# ============================================================================

class ThirdPartyWeatherAPI:
    """
    Third-party weather API (Adaptee).
    Returns data in a different format than we need.
    """
    
    def fetch_weather_data(self, city: str) -> dict:
        """
        Fetch weather data.
        
        Args:
            city: City name
            
        Returns:
            Weather data in third-party format
        """
        # Simulated API response
        return {
            "temp_f": 72,
            "condition_code": 1,
            "humidity_pct": 65,
            "location_name": city
        }


class WeatherService(ABC):
    """
    Our application's weather service interface (Target).
    """
    
    @abstractmethod
    def get_temperature(self, city: str) -> float:
        """Get temperature in Celsius."""
        pass
    
    @abstractmethod
    def get_condition(self, city: str) -> str:
        """Get weather condition description."""
        pass


class WeatherAPIAdapter(WeatherService):
    """
    Adapter that converts third-party API to our interface.
    """
    
    def __init__(self, api: ThirdPartyWeatherAPI):
        """
        Initialize with third-party API.
        
        Args:
            api: Third-party weather API
        """
        self.api = api
        
        # Mapping for condition codes
        self.condition_map = {
            1: "Sunny",
            2: "Cloudy",
            3: "Rainy",
            4: "Snowy"
        }
    
    def get_temperature(self, city: str) -> float:
        """
        Get temperature in Celsius.
        
        Args:
            city: City name
            
        Returns:
            Temperature in Celsius
        """
        data = self.api.fetch_weather_data(city)
        # Convert Fahrenheit to Celsius
        fahrenheit = data["temp_f"]
        celsius = (fahrenheit - 32) * 5 / 9
        return round(celsius, 1)
    
    def get_condition(self, city: str) -> str:
        """
        Get weather condition.
        
        Args:
            city: City name
            
        Returns:
            Human-readable condition
        """
        data = self.api.fetch_weather_data(city)
        code = data["condition_code"]
        return self.condition_map.get(code, "Unknown")


# Example usage
def demonstrate_adapter_pattern():
    """Demonstrate the adapter pattern with practical examples."""
    
    print("=" * 70)
    print("ADAPTER PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Media Player
    print("Example 1: Modern Media Player with Adapter\n")
    
    player = ModernAudioPlayer()
    
    print("Playing different media formats:")
    player.play("mp3", "song.mp3")
    player.play("mp4", "video.mp4")
    player.play("vlc", "movie.vlc")
    player.play("avi", "clip.avi")  # Unsupported
    
    print("\n" + "-" * 70 + "\n")
    
    # Example 2: Old Music System Adapter
    print("Example 2: Playing Modern Files on Old System\n")
    
    # Modern files
    mp3 = MP3File("song.mp3")
    wav = WAVFile("audio.wav")
    flac = FLACFile("album.flac", 1411)
    
    print("Modern audio player:")
    mp3.play()
    wav.play()
    
    # Adapt FLAC
    flac_adapted = FLACAdapter(flac)
    flac_adapted.play()
    
    print("\n" + "-" * 70 + "\n")
    
    # Example 3: Cassette Tape Adapter
    print("Example 3: Playing Cassette Tapes as Modern Files\n")
    
    # Legacy cassette
    cassette = CassetteTape("A", "Greatest Hits 1985")
    
    # Adapt cassette to modern interface
    adapted_cassette = CassetteAdapter(cassette)
    adapted_cassette.play()
    
    print("\n" + "-" * 70 + "\n")
    
    # Example 4: Weather API Adapter
    print("Example 4: Third-Party API Adapter\n")
    
    # Third-party API with incompatible interface
    third_party_api = ThirdPartyWeatherAPI()
    
    # Adapt it to our interface
    weather_service = WeatherAPIAdapter(third_party_api)
    
    city = "San Francisco"
    temp = weather_service.get_temperature(city)
    condition = weather_service.get_condition(city)
    
    print(f"   Weather in {city}:")
    print(f"   Temperature: {temp}°C")
    print(f"   Condition: {condition}")
    
    print("\n" + "=" * 70)


# Benefits and Drawbacks:
"""
✅ BENEFITS:
1. Single Responsibility: Separates interface conversion from business logic
2. Open/Closed: Can introduce new adapters without changing existing code
3. Reusability: Allows reuse of existing incompatible classes
4. Flexibility: Multiple adapters can adapt same class differently
5. Legacy Integration: Makes old code work with new systems
6. Third-Party Integration: Wraps external libraries cleanly

❌ DRAWBACKS:
1. Increased Complexity: Additional layer of abstraction
2. Performance Overhead: Extra method calls
3. Many Adapters: Can lead to many small classes
4. Maintenance: Need to update adapters when adaptee changes

💡 WHEN TO USE:
- Integrating third-party libraries
- Working with legacy code
- Making incompatible interfaces compatible
- Standardizing interfaces across multiple systems
- Wrapping classes you can't modify

🎯 ADAPTER vs SIMILAR PATTERNS:

Adapter vs Facade:
- Adapter: Converts one interface to another
- Facade: Simplifies a complex subsystem
- Adapter wraps single class, Facade wraps many

Adapter vs Decorator:
- Adapter: Changes interface
- Decorator: Adds behavior while keeping interface
- Adapter enables compatibility, Decorator enhances functionality

Adapter vs Proxy:
- Adapter: Different interface
- Proxy: Same interface, controls access
- Adapter converts, Proxy controls

🔧 IMPLEMENTATION APPROACHES:

1. Object Adapter (Composition):
   - Holds reference to adaptee
   - More flexible
   - Can adapt multiple adaptees
   - Example: All examples above

2. Class Adapter (Inheritance):
   - Inherits from adaptee
   - Less flexible
   - Can't adapt multiple classes
   - Example:
     class Adapter(Target, Adaptee):
         def target_method(self):
             return self.adaptee_method()

Python usually prefers composition (object adapter).

🐍 PYTHON-SPECIFIC NOTES:
- Duck typing reduces need for adapters
- Can use __getattr__ for automatic forwarding
- Multiple inheritance allows class adapters
- Decorators can act as adapters

ADVANCED TECHNIQUE - Dynamic Adapter:

class DynamicAdapter:
    def __init__(self, obj, **method_map):
        self.obj = obj
        self.method_map = method_map
    
    def __getattr__(self, name):
        if name in self.method_map:
            return getattr(self.obj, self.method_map[name])
        return getattr(self.obj, name)

# Usage:
adapted = DynamicAdapter(
    old_obj,
    new_method='old_method',
    another_method='legacy_method'
)

🔍 REAL-WORLD EXAMPLES:
- Java's Arrays.asList() - adapts array to List
- Python's io.TextIOWrapper - adapts binary to text
- Database drivers - adapt different databases to common interface
- Payment gateways - adapt different payment providers
- Cloud storage - adapt S3, Azure Blob, Google Cloud Storage
- GUI frameworks - adapt platform-specific widgets

🌟 BEST PRACTICES:
1. Keep adapters thin - just interface conversion
2. Don't add business logic to adapters
3. Make adapter transparent to client
4. Consider two-way adapters for bidirectional conversion
5. Document which interface is being adapted and why
6. Use descriptive adapter names (e.g., PayPalToStripeAdapter)

⚠️ COMMON MISTAKES:
1. Adding business logic to adapter
2. Making adapter too complex
3. Not handling all methods of target interface
4. Creating adapters when inheritance would work
5. Using adapter when you can modify the original class
"""


if __name__ == "__main__":
    demonstrate_adapter_pattern()