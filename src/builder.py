"""
BUILDER PATTERN - Creational Design Pattern

Intent:
    Separate the construction of a complex object from its representation,
    allowing the same construction process to create different representations.

Problem it solves:
    - Creating objects with many optional parameters (avoiding "telescoping constructors")
    - Step-by-step construction of complex objects
    - Creating different representations of the same object

Real-world analogy:
    Think of building a custom car. You don't get the entire car at once.
    Instead, you choose the engine, then the color, then add features like
    sunroof, GPS, etc. The builder assembles everything step by step.

When to use:
    - When an object has many optional parameters
    - When you want to create different representations of an object
    - When construction requires multiple steps
    - When you want immutable objects built incrementally
"""

from typing import Optional


# Step 1: The Product - the complex object we want to build
class Computer:
    """
    The complex object we're building.
    A computer has many components, some required, some optional.
    """
    
    def __init__(self):
        # Required components
        self.cpu: Optional[str] = None
        self.ram: Optional[int] = None  # in GB
        
        # Optional components
        self.gpu: Optional[str] = None
        self.storage: Optional[int] = None  # in GB
        self.storage_type: str = "HDD"
        self.motherboard: Optional[str] = None
        self.power_supply: Optional[int] = None  # in Watts
        self.case: str = "Standard"
        self.cooling: str = "Air"
        self.rgb_lighting: bool = False
        self.wifi: bool = False
    
    def __str__(self) -> str:
        """String representation of the computer configuration."""
        specs = []
        specs.append("🖥️  Computer Configuration:")
        specs.append(f"   CPU: {self.cpu}")
        specs.append(f"   RAM: {self.ram}GB")
        
        if self.gpu:
            specs.append(f"   GPU: {self.gpu}")
        
        if self.storage:
            specs.append(f"   Storage: {self.storage}GB {self.storage_type}")
        
        if self.motherboard:
            specs.append(f"   Motherboard: {self.motherboard}")
        
        if self.power_supply:
            specs.append(f"   Power Supply: {self.power_supply}W")
        
        specs.append(f"   Case: {self.case}")
        specs.append(f"   Cooling: {self.cooling}")
        
        if self.rgb_lighting:
            specs.append("   RGB Lighting: Yes 🌈")
        
        if self.wifi:
            specs.append("   WiFi: Enabled 📡")
        
        return "\n".join(specs)


# Step 2: The Builder - handles construction step by step
class ComputerBuilder:
    """
    Builder class for constructing Computer objects step by step.
    
    This allows for a fluent interface where methods can be chained together.
    Each method returns 'self' to enable method chaining.
    """
    
    def __init__(self):
        """Initialize a new builder with a fresh Computer object."""
        self._computer = Computer()
    
    def set_cpu(self, cpu: str) -> 'ComputerBuilder':
        """
        Set the CPU.
        
        Args:
            cpu: CPU model (e.g., "Intel i9-13900K")
            
        Returns:
            Self for method chaining
        """
        self._computer.cpu = cpu
        return self
    
    def set_ram(self, ram_gb: int) -> 'ComputerBuilder':
        """
        Set the RAM amount.
        
        Args:
            ram_gb: Amount of RAM in gigabytes
            
        Returns:
            Self for method chaining
        """
        self._computer.ram = ram_gb
        return self
    
    def set_gpu(self, gpu: str) -> 'ComputerBuilder':
        """
        Set the GPU (optional).
        
        Args:
            gpu: GPU model (e.g., "NVIDIA RTX 4090")
            
        Returns:
            Self for method chaining
        """
        self._computer.gpu = gpu
        return self
    
    def set_storage(self, storage_gb: int, storage_type: str = "SSD") -> 'ComputerBuilder':
        """
        Set the storage configuration.
        
        Args:
            storage_gb: Storage capacity in gigabytes
            storage_type: Type of storage ("SSD" or "HDD")
            
        Returns:
            Self for method chaining
        """
        self._computer.storage = storage_gb
        self._computer.storage_type = storage_type
        return self
    
    def set_motherboard(self, motherboard: str) -> 'ComputerBuilder':
        """
        Set the motherboard.
        
        Args:
            motherboard: Motherboard model
            
        Returns:
            Self for method chaining
        """
        self._computer.motherboard = motherboard
        return self
    
    def set_power_supply(self, watts: int) -> 'ComputerBuilder':
        """
        Set the power supply wattage.
        
        Args:
            watts: Power supply wattage
            
        Returns:
            Self for method chaining
        """
        self._computer.power_supply = watts
        return self
    
    def set_case(self, case: str) -> 'ComputerBuilder':
        """
        Set the computer case type.
        
        Args:
            case: Case model
            
        Returns:
            Self for method chaining
        """
        self._computer.case = case
        return self
    
    def set_cooling(self, cooling: str) -> 'ComputerBuilder':
        """
        Set the cooling system.
        
        Args:
            cooling: Cooling type ("Air" or "Liquid")
            
        Returns:
            Self for method chaining
        """
        self._computer.cooling = cooling
        return self
    
    def enable_rgb_lighting(self) -> 'ComputerBuilder':
        """
        Enable RGB lighting.
        
        Returns:
            Self for method chaining
        """
        self._computer.rgb_lighting = True
        return self
    
    def enable_wifi(self) -> 'ComputerBuilder':
        """
        Enable WiFi connectivity.
        
        Returns:
            Self for method chaining
        """
        self._computer.wifi = True
        return self
    
    def build(self) -> Computer:
        """
        Build and return the final Computer object.
        
        Returns:
            The constructed Computer instance
            
        Raises:
            ValueError: If required components are missing
        """
        # Validate that required components are set
        if not self._computer.cpu:
            raise ValueError("CPU is required to build a computer")
        if not self._computer.ram:
            raise ValueError("RAM is required to build a computer")
        
        # Return the built computer
        computer = self._computer
        
        # Create a new computer for the next build
        self._computer = Computer()
        
        return computer
    
    def reset(self) -> None:
        """Reset the builder to start building a new computer."""
        self._computer = Computer()


# Step 3: Director (optional) - defines common building sequences
class ComputerDirector:
    """
    Optional Director class that defines common computer configurations.
    
    This encapsulates specific build sequences for common use cases.
    """
    
    def __init__(self, builder: ComputerBuilder):
        """
        Initialize director with a builder.
        
        Args:
            builder: The builder to use for construction
        """
        self._builder = builder
    
    def build_gaming_pc(self) -> Computer:
        """Build a high-end gaming PC configuration."""
        return (self._builder
                .set_cpu("Intel i9-13900K")
                .set_ram(32)
                .set_gpu("NVIDIA RTX 4090")
                .set_storage(2000, "NVMe SSD")
                .set_motherboard("ASUS ROG Maximus Z790")
                .set_power_supply(1000)
                .set_case("NZXT H510 Elite")
                .set_cooling("Liquid")
                .enable_rgb_lighting()
                .enable_wifi()
                .build())
    
    def build_office_pc(self) -> Computer:
        """Build a basic office PC configuration."""
        return (self._builder
                .set_cpu("Intel i5-12400")
                .set_ram(16)
                .set_storage(500, "SSD")
                .set_motherboard("MSI B660M")
                .set_power_supply(500)
                .enable_wifi()
                .build())
    
    def build_workstation(self) -> Computer:
        """Build a professional workstation configuration."""
        return (self._builder
                .set_cpu("AMD Threadripper PRO 5975WX")
                .set_ram(128)
                .set_gpu("NVIDIA RTX A6000")
                .set_storage(4000, "NVMe SSD")
                .set_motherboard("ASUS Pro WS WRX80E-SAGE")
                .set_power_supply(1200)
                .set_case("Fractal Design Define 7")
                .set_cooling("Liquid")
                .enable_wifi()
                .build())


# Example usage
def demonstrate_builder_pattern():
    """Demonstrate the builder pattern with practical examples."""
    
    print("=" * 70)
    print("BUILDER PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Building a custom computer using fluent interface
    print("Example 1: Building a custom gaming PC\n")
    
    gaming_pc = (ComputerBuilder()
                 .set_cpu("Intel i9-13900K")
                 .set_ram(32)
                 .set_gpu("NVIDIA RTX 4090")
                 .set_storage(2000, "NVMe SSD")
                 .set_motherboard("ASUS ROG Maximus Z790")
                 .set_power_supply(1000)
                 .set_case("NZXT H510 Elite")
                 .set_cooling("Liquid")
                 .enable_rgb_lighting()
                 .enable_wifi()
                 .build())
    
    print(gaming_pc)
    print()
    print("-" * 70)
    print()
    
    # Example 2: Building a minimal office PC
    print("Example 2: Building a basic office PC\n")
    
    office_pc = (ComputerBuilder()
                 .set_cpu("Intel i5-12400")
                 .set_ram(16)
                 .set_storage(500, "SSD")
                 .enable_wifi()
                 .build())
    
    print(office_pc)
    print()
    print("-" * 70)
    print()
    
    # Example 3: Using Director for predefined configurations
    print("Example 3: Using Director for predefined configurations\n")
    
    builder = ComputerBuilder()
    director = ComputerDirector(builder)
    
    print("Building a professional workstation:\n")
    workstation = director.build_workstation()
    print(workstation)
    print()
    print("-" * 70)
    print()
    
    # Example 4: Building multiple computers with the same builder
    print("Example 4: Building multiple computers\n")
    
    builder = ComputerBuilder()
    
    print("Budget Build #1:")
    budget_pc1 = (builder
                  .set_cpu("Intel i3-12100")
                  .set_ram(8)
                  .set_storage(256, "SSD")
                  .build())
    print(budget_pc1)
    print()
    
    print("Budget Build #2:")
    budget_pc2 = (builder
                  .set_cpu("AMD Ryzen 5 5600")
                  .set_ram(16)
                  .set_storage(512, "SSD")
                  .enable_wifi()
                  .build())
    print(budget_pc2)
    print()
    
    print("=" * 70)


# Benefits of Builder Pattern:
"""
✅ BENEFITS:
1. Step-by-step construction: Build complex objects incrementally
2. Readability: Fluent interface makes code self-documenting
3. Flexibility: Different representations with same construction process
4. Immutability: Can create immutable objects (with slight modification)
5. No telescoping constructors: Avoids constructors with many parameters
6. Reusability: Can reuse the same builder for multiple objects

❌ DRAWBACKS:
1. More code: Requires creating additional builder classes
2. Complexity: May be overkill for simple objects
3. Not thread-safe: Requires synchronization for concurrent use

💡 WHEN TO USE:
- Object has many parameters (especially optional ones)
- Construction requires multiple steps
- Need different representations of an object
- Want to enforce step-by-step construction
- Creating complex immutable objects

🔍 COMPARISON WITH OTHER PATTERNS:
- Factory: Creates objects in one step vs Builder's multi-step process
- Prototype: Clones existing objects vs Builder constructs from scratch
- Abstract Factory: Creates families of objects vs Builder creates one complex object
"""


if __name__ == "__main__":
    demonstrate_builder_pattern()