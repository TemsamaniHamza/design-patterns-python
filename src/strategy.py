"""
STRATEGY PATTERN - Behavioral Design Pattern

Intent:
    Define a family of algorithms, encapsulate each one, and make them
    interchangeable. Strategy lets the algorithm vary independently from
    clients that use it.

Problem it solves:
    - Need to switch between different algorithms at runtime
    - Want to avoid multiple conditional statements (if/else, switch)
    - Need to isolate algorithm implementation details

Real-world analogy:
    Think of traveling to the airport. You can choose different strategies:
    - Car (fast, expensive, parking hassle)
    - Bus (cheap, slow)
    - Taxi (convenient, moderate cost)
    - Train (fast, scheduled times)
    
    Each is a different strategy to achieve the same goal, and you pick
    based on your needs (time, cost, convenience).

When to use:
    - Multiple algorithms for the same task
    - Need to switch algorithms at runtime
    - Want to avoid complex conditionals
    - Algorithms have different trade-offs

Also known as: Policy Pattern
"""

from abc import ABC, abstractmethod
from typing import List, Tuple


# Step 1: Define the Strategy interface
class PaymentStrategy(ABC):
    """
    Abstract strategy for payment processing.
    
    All concrete payment strategies must implement this interface.
    """
    
    @abstractmethod
    def pay(self, amount: float) -> None:
        """
        Process payment.
        
        Args:
            amount: Amount to pay
        """
        pass
    
    @abstractmethod
    def validate(self) -> bool:
        """
        Validate payment method.
        
        Returns:
            True if valid, False otherwise
        """
        pass


# Step 2: Concrete Strategies - Different payment methods
class CreditCardPayment(PaymentStrategy):
    """Credit card payment strategy."""
    
    def __init__(self, card_number: str, name: str, expiry: str, cvv: str):
        """
        Initialize credit card payment.
        
        Args:
            card_number: Credit card number
            name: Cardholder name
            expiry: Expiry date (MM/YY)
            cvv: Security code
        """
        self.card_number = card_number
        self.name = name
        self.expiry = expiry
        self.cvv = cvv
    
    def validate(self) -> bool:
        """Validate credit card details."""
        # Simplified validation
        return (len(self.card_number) == 19 and 
                len(self.cvv) == 3 and 
                "/" in self.expiry)
    
    def pay(self, amount: float) -> None:
        """Process credit card payment."""
        if not self.validate():
            print("   ❌ Invalid credit card details!")
            return
        
        # Mask card number for security
        masked = f"****-****-****-{self.card_number[-4:]}"
        print(f"   💳 Processing credit card payment...")
        print(f"   Card: {masked}")
        print(f"   Amount: ${amount:.2f}")
        print(f"   ✅ Payment successful!")


class PayPalPayment(PaymentStrategy):
    """PayPal payment strategy."""
    
    def __init__(self, email: str, password: str):
        """
        Initialize PayPal payment.
        
        Args:
            email: PayPal account email
            password: Account password
        """
        self.email = email
        self.password = password
    
    def validate(self) -> bool:
        """Validate PayPal credentials."""
        # Simplified validation
        return "@" in self.email and len(self.password) >= 6
    
    def pay(self, amount: float) -> None:
        """Process PayPal payment."""
        if not self.validate():
            print("   ❌ Invalid PayPal credentials!")
            return
        
        print(f"   🅿️  Processing PayPal payment...")
        print(f"   Account: {self.email}")
        print(f"   Amount: ${amount:.2f}")
        print(f"   ✅ Payment successful!")


class CryptoPayment(PaymentStrategy):
    """Cryptocurrency payment strategy."""
    
    def __init__(self, wallet_address: str, crypto_type: str = "Bitcoin"):
        """
        Initialize crypto payment.
        
        Args:
            wallet_address: Crypto wallet address
            crypto_type: Type of cryptocurrency
        """
        self.wallet_address = wallet_address
        self.crypto_type = crypto_type
    
    def validate(self) -> bool:
        """Validate wallet address."""
        # Simplified validation
        return len(self.wallet_address) >= 20
    
    def pay(self, amount: float) -> None:
        """Process cryptocurrency payment."""
        if not self.validate():
            print("   ❌ Invalid wallet address!")
            return
        
        print(f"   ₿  Processing {self.crypto_type} payment...")
        print(f"   Wallet: {self.wallet_address[:10]}...{self.wallet_address[-6:]}")
        print(f"   Amount: ${amount:.2f}")
        print(f"   ✅ Payment successful!")


# Step 3: Context - Uses a strategy
class ShoppingCart:
    """
    Shopping cart that uses payment strategies.
    
    The context doesn't know about concrete payment strategies,
    it just uses the strategy interface.
    """
    
    def __init__(self):
        """Initialize empty shopping cart."""
        self.items: List[Tuple[str, float]] = []
    
    def add_item(self, name: str, price: float) -> None:
        """
        Add item to cart.
        
        Args:
            name: Item name
            price: Item price
        """
        self.items.append((name, price))
    
    def calculate_total(self) -> float:
        """
        Calculate total price.
        
        Returns:
            Total price of all items
        """
        return sum(price for _, price in self.items)
    
    def checkout(self, payment_strategy: PaymentStrategy) -> None:
        """
        Checkout using specified payment strategy.
        
        Args:
            payment_strategy: Payment method to use
        """
        total = self.calculate_total()
        payment_strategy.pay(total)


# Advanced Example: Sorting Strategies
class SortStrategy(ABC):
    """Abstract strategy for sorting algorithms."""
    
    @abstractmethod
    def sort(self, data: List[int]) -> List[int]:
        """
        Sort data.
        
        Args:
            data: Data to sort
            
        Returns:
            Sorted data
        """
        pass


class BubbleSort(SortStrategy):
    """Bubble sort algorithm - O(n²)."""
    
    def sort(self, data: List[int]) -> List[int]:
        """Implement bubble sort."""
        arr = data.copy()
        n = len(arr)
        
        print("   🔄 Using Bubble Sort (O(n²))")
        
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        
        return arr


class QuickSort(SortStrategy):
    """Quick sort algorithm - O(n log n)."""
    
    def sort(self, data: List[int]) -> List[int]:
        """Implement quick sort."""
        print("   ⚡ Using Quick Sort (O(n log n))")
        return self._quick_sort(data.copy())
    
    def _quick_sort(self, arr: List[int]) -> List[int]:
        """Quick sort helper."""
        if len(arr) <= 1:
            return arr
        
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        
        return self._quick_sort(left) + middle + self._quick_sort(right)


class MergeSort(SortStrategy):
    """Merge sort algorithm - O(n log n)."""
    
    def sort(self, data: List[int]) -> List[int]:
        """Implement merge sort."""
        print("   🔀 Using Merge Sort (O(n log n))")
        return self._merge_sort(data.copy())
    
    def _merge_sort(self, arr: List[int]) -> List[int]:
        """Merge sort helper."""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = self._merge_sort(arr[:mid])
        right = self._merge_sort(arr[mid:])
        
        return self._merge(left, right)
    
    def _merge(self, left: List[int], right: List[int]) -> List[int]:
        """Merge two sorted lists."""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result


class Sorter:
    """Context that uses sorting strategies."""
    
    def __init__(self, strategy: SortStrategy):
        """
        Initialize sorter with strategy.
        
        Args:
            strategy: Sorting strategy to use
        """
        self._strategy = strategy
    
    def set_strategy(self, strategy: SortStrategy) -> None:
        """
        Change sorting strategy at runtime.
        
        Args:
            strategy: New sorting strategy
        """
        self._strategy = strategy
    
    def sort(self, data: List[int]) -> List[int]:
        """
        Sort data using current strategy.
        
        Args:
            data: Data to sort
            
        Returns:
            Sorted data
        """
        return self._strategy.sort(data)


# Another Example: Compression Strategies
class CompressionStrategy(ABC):
    """Abstract strategy for file compression."""
    
    @abstractmethod
    def compress(self, filename: str) -> None:
        """
        Compress file.
        
        Args:
            filename: File to compress
        """
        pass


class ZipCompression(CompressionStrategy):
    """ZIP compression strategy."""
    
    def compress(self, filename: str) -> None:
        """Compress using ZIP."""
        print(f"   📦 Compressing '{filename}' using ZIP...")
        print(f"   ✅ Created: {filename}.zip")


class RarCompression(CompressionStrategy):
    """RAR compression strategy."""
    
    def compress(self, filename: str) -> None:
        """Compress using RAR."""
        print(f"   📦 Compressing '{filename}' using RAR...")
        print(f"   ✅ Created: {filename}.rar")


class TarGzCompression(CompressionStrategy):
    """TAR.GZ compression strategy."""
    
    def compress(self, filename: str) -> None:
        """Compress using TAR.GZ."""
        print(f"   📦 Compressing '{filename}' using TAR.GZ...")
        print(f"   ✅ Created: {filename}.tar.gz")


class FileCompressor:
    """Context for file compression."""
    
    def compress_file(self, filename: str, strategy: CompressionStrategy) -> None:
        """
        Compress file using specified strategy.
        
        Args:
            filename: File to compress
            strategy: Compression strategy to use
        """
        strategy.compress(filename)


# Example usage
def demonstrate_strategy_pattern():
    """Demonstrate the strategy pattern with practical examples."""
    
    print("=" * 70)
    print("STRATEGY PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Payment Strategies
    print("Example 1: E-commerce Payment Processing\n")
    
    cart = ShoppingCart()
    cart.add_item("Laptop", 999.99)
    cart.add_item("Mouse", 29.99)
    cart.add_item("Keyboard", 79.99)
    
    print("🛒 Shopping Cart:")
    for item, price in cart.items:
        print(f"   • {item}: ${price:.2f}")
    print(f"\n💰 Total: ${cart.calculate_total():.2f}\n")
    
    # Pay with credit card
    print("Payment Method 1: Credit Card")
    credit_card = CreditCardPayment(
        "1234-5678-9012-3456",
        "John Doe",
        "12/25",
        "123"
    )
    cart.checkout(credit_card)
    
    print("\n" + "-" * 70 + "\n")
    
    # Pay with PayPal
    print("Payment Method 2: PayPal")
    paypal = PayPalPayment("john@example.com", "secure_password")
    cart.checkout(paypal)
    
    print("\n" + "-" * 70 + "\n")
    
    # Pay with Cryptocurrency
    print("Payment Method 3: Cryptocurrency")
    crypto = CryptoPayment("1A2B3C4D5E6F7G8H9I0J1K2L3M4N5O6P", "Bitcoin")
    cart.checkout(crypto)
    
    print("\n" + "=" * 70 + "\n")
    
    # Example 2: Sorting Strategies
    print("Example 2: Sorting Algorithms\n")
    
    data = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 23]
    print(f"Original data: {data}\n")
    
    # Try different sorting strategies
    sorter = Sorter(BubbleSort())
    result = sorter.sort(data)
    print(f"   Result: {result}\n")
    
    # Switch to quick sort
    sorter.set_strategy(QuickSort())
    result = sorter.sort(data)
    print(f"   Result: {result}\n")
    
    # Switch to merge sort
    sorter.set_strategy(MergeSort())
    result = sorter.sort(data)
    print(f"   Result: {result}\n")
    
    print("=" * 70 + "\n")
    
    # Example 3: Compression Strategies
    print("Example 3: File Compression\n")
    
    compressor = FileCompressor()
    filename = "my_document.txt"
    
    print(f"Compressing '{filename}' with different formats:\n")
    
    compressor.compress_file(filename, ZipCompression())
    print()
    
    compressor.compress_file(filename, RarCompression())
    print()
    
    compressor.compress_file(filename, TarGzCompression())
    
    print("\n" + "=" * 70)


# Benefits and Drawbacks:
"""
✅ BENEFITS:
1. Open/Closed Principle: Easy to add new strategies without modifying context
2. Runtime Flexibility: Switch algorithms at runtime
3. Eliminates Conditionals: Avoids complex if/else chains
4. Isolation: Each algorithm is isolated in its own class
5. Testability: Easy to test each strategy independently
6. Reusability: Strategies can be reused across different contexts

❌ DRAWBACKS:
1. Increased Classes: More classes to maintain
2. Client Awareness: Clients must know about different strategies
3. Communication Overhead: May need to pass data between context and strategy
4. Overkill for Simple Cases: May be unnecessary if algorithms rarely change

💡 WHEN TO USE:
- Multiple algorithms for the same task
- Need to switch algorithms at runtime
- Want to avoid conditional statements
- Algorithms have different performance characteristics
- Want to hide implementation details of algorithms

🎯 COMMON USE CASES:
- Payment processing (credit card, PayPal, crypto)
- Sorting algorithms (bubble, quick, merge)
- Compression (zip, rar, tar.gz)
- Routing (shortest path, fastest, cheapest)
- Validation rules (email, phone, credit card)
- Pricing strategies (regular, discounted, premium)
- Logging (file, console, database, cloud)
- Authentication (password, OAuth, SAML, biometric)

🔄 RELATED PATTERNS:
- State Pattern: Similar structure, but State changes behavior based on state
- Template Method: Defines skeleton, lets subclasses override steps
- Command Pattern: Encapsulates a request as an object

🌟 STRATEGY vs STATE:
Strategy Pattern:
- Client chooses the strategy
- Strategies are usually stateless
- Focus on interchangeable algorithms

State Pattern:
- Object changes its own state
- States maintain state
- Focus on state-dependent behavior

🐍 PYTHON-SPECIFIC TIPS:
1. Can use functions as strategies (Python functions are first-class)
2. Can use lambdas for simple strategies
3. Can use decorators to add strategy behavior
4. Can use __call__ to make objects callable

PYTHONIC ALTERNATIVE - Functions as Strategies:

# Instead of classes:
def credit_card_payment(amount):
    print(f"Paying ${amount} with credit card")

def paypal_payment(amount):
    print(f"Paying ${amount} with PayPal")

# Use directly:
cart.checkout(credit_card_payment)
cart.checkout(paypal_payment)

However, classes are better when strategies need state!

🔧 BEST PRACTICES:
1. Keep strategies focused on single algorithm
2. Make strategies stateless when possible
3. Use dependency injection to provide strategies
4. Document when to use each strategy
5. Consider performance characteristics of each strategy
6. Provide sensible defaults

🌟 REAL-WORLD EXAMPLES:
- JavaScript Array.sort() accepts comparison functions
- Java Collections.sort() with Comparator
- Python sorted() with key parameter
- Strategy pattern in game AI (aggressive, defensive, balanced)
- Route planning (fastest, shortest, scenic)
"""


if __name__ == "__main__":
    demonstrate_strategy_pattern()