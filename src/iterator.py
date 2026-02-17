"""
ITERATOR PATTERN - Behavioral Design Pattern

Intent:
    Provide a way to access elements of a collection sequentially without
    exposing the underlying representation (list, stack, tree, etc.).

Problem it solves:
    - Need to traverse different data structures uniformly
    - Want to hide internal implementation of collections
    - Support multiple traversal methods for the same collection

Real-world analogy:
    Think of a TV remote control. You can navigate through channels using
    "next" and "previous" buttons without knowing how channels are stored
    internally (array, linked list, etc.). The remote provides a uniform
    interface for channel traversal.

When to use:
    - Custom collections
    - Multiple traversal algorithms
    - Hide collection implementation
    - Simplify collection interface

Note: In Python, iterators are built into the language via __iter__ and __next__
"""

from abc import ABC, abstractmethod
from typing import Any, List, Optional, Iterator as TypingIterator


# Python uses the Iterator Protocol:
# 1. __iter__() - Returns the iterator object
# 2. __next__() - Returns the next item or raises StopIteration


# Example 1: Custom Playlist Iterator
class Song:
    """Represents a song in a playlist."""
    
    def __init__(self, title: str, artist: str, duration: int = 180):
        """
        Initialize a song.
        
        Args:
            title: Song title
            artist: Artist name
            duration: Duration in seconds
        """
        self.title = title
        self.artist = artist
        self.duration = duration
    
    def __str__(self) -> str:
        """String representation of the song."""
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f'"{self.title}" by {self.artist} ({minutes}:{seconds:02d})'


class PlaylistIterator:
    """
    Iterator for traversing a playlist.
    
    This is the concrete iterator that knows how to traverse the playlist.
    """
    
    def __init__(self, songs: List[Song]):
        """
        Initialize the iterator.
        
        Args:
            songs: List of songs to iterate over
        """
        self._songs = songs
        self._position = 0
    
    def __iter__(self) -> 'PlaylistIterator':
        """
        Return the iterator object itself.
        
        This allows the iterator to be used in for loops.
        """
        return self
    
    def __next__(self) -> Song:
        """
        Return the next song in the playlist.
        
        Returns:
            Next song
            
        Raises:
            StopIteration: When no more songs are available
        """
        if self._position >= len(self._songs):
            raise StopIteration
        
        song = self._songs[self._position]
        self._position += 1
        return song
    
    def has_next(self) -> bool:
        """Check if there are more songs."""
        return self._position < len(self._songs)


class Playlist:
    """
    Collection of songs (Iterable).
    
    This demonstrates how to make a custom collection iterable.
    """
    
    def __init__(self, name: str):
        """
        Initialize playlist.
        
        Args:
            name: Playlist name
        """
        self.name = name
        self._songs: List[Song] = []
    
    def add_song(self, title: str, artist: str, duration: int = 180) -> None:
        """
        Add a song to the playlist.
        
        Args:
            title: Song title
            artist: Artist name
            duration: Duration in seconds
        """
        song = Song(title, artist, duration)
        self._songs.append(song)
    
    def __iter__(self) -> PlaylistIterator:
        """
        Return an iterator for the playlist.
        
        This makes the Playlist iterable (can be used in for loops).
        """
        return PlaylistIterator(self._songs)
    
    def __len__(self) -> int:
        """Return number of songs in playlist."""
        return len(self._songs)


# Example 2: Book Collection with Multiple Iterator Types
class Book:
    """Represents a book."""
    
    def __init__(self, title: str, author: str, year: int):
        """
        Initialize a book.
        
        Args:
            title: Book title
            author: Author name
            year: Publication year
        """
        self.title = title
        self.author = author
        self.year = year
    
    def __str__(self) -> str:
        """String representation of the book."""
        return f'"{self.title}" by {self.author} ({self.year})'


class BookCollection:
    """
    Collection of books with multiple traversal methods.
    
    Demonstrates providing different iterators for the same collection.
    """
    
    def __init__(self):
        """Initialize empty book collection."""
        self._books: List[Book] = []
    
    def add_book(self, title: str, author: str, year: int) -> None:
        """
        Add a book to the collection.
        
        Args:
            title: Book title
            author: Author name
            year: Publication year
        """
        book = Book(title, author, year)
        self._books.append(book)
    
    def __iter__(self) -> TypingIterator[Book]:
        """
        Default iterator - iterates in insertion order.
        
        Returns:
            Iterator over books
        """
        return iter(self._books)
    
    def iter_by_year(self, reverse: bool = False) -> TypingIterator[Book]:
        """
        Iterator that traverses books sorted by publication year.
        
        Args:
            reverse: If True, iterate from newest to oldest
            
        Returns:
            Iterator over books sorted by year
        """
        sorted_books = sorted(self._books, key=lambda b: b.year, reverse=reverse)
        return iter(sorted_books)
    
    def iter_by_author(self) -> TypingIterator[Book]:
        """
        Iterator that traverses books sorted by author name.
        
        Returns:
            Iterator over books sorted by author
        """
        sorted_books = sorted(self._books, key=lambda b: b.author)
        return iter(sorted_books)
    
    def iter_by_title(self) -> TypingIterator[Book]:
        """
        Iterator that traverses books sorted by title.
        
        Returns:
            Iterator over books sorted by title
        """
        sorted_books = sorted(self._books, key=lambda b: b.title)
        return iter(sorted_books)


# Example 3: Custom Range Iterator (demonstrating from scratch)
class CustomRange:
    """
    Custom implementation of Python's range() function.
    
    This demonstrates building an iterator from scratch.
    """
    
    def __init__(self, start: int, end: int, step: int = 1):
        """
        Initialize range iterator.
        
        Args:
            start: Starting value
            end: Ending value (exclusive)
            step: Step size
        """
        self.start = start
        self.end = end
        self.step = step
        self.current = start
    
    def __iter__(self) -> 'CustomRange':
        """Return the iterator object."""
        self.current = self.start
        return self
    
    def __next__(self) -> int:
        """
        Return the next value in the range.
        
        Returns:
            Next integer value
            
        Raises:
            StopIteration: When range is exhausted
        """
        if (self.step > 0 and self.current >= self.end) or \
           (self.step < 0 and self.current <= self.end):
            raise StopIteration
        
        value = self.current
        self.current += self.step
        return value


# Example 4: Tree Iterator (demonstrating complex data structure)
class TreeNode:
    """Node in a binary tree."""
    
    def __init__(self, value: Any):
        """
        Initialize tree node.
        
        Args:
            value: Node value
        """
        self.value = value
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None


class BinaryTree:
    """
    Binary tree with in-order traversal iterator.
    
    Demonstrates iterating over a complex data structure.
    """
    
    def __init__(self):
        """Initialize empty binary tree."""
        self.root: Optional[TreeNode] = None
    
    def insert(self, value: Any) -> None:
        """
        Insert a value into the tree.
        
        Args:
            value: Value to insert
        """
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node: TreeNode, value: Any) -> None:
        """Helper method to insert recursively."""
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)
    
    def __iter__(self) -> TypingIterator[Any]:
        """
        Return in-order iterator.
        
        In-order traversal: left -> root -> right
        """
        return self._inorder_traversal(self.root)
    
    def _inorder_traversal(self, node: Optional[TreeNode]) -> TypingIterator[Any]:
        """
        Generator function for in-order traversal.
        
        Python generators are a convenient way to create iterators!
        """
        if node is not None:
            # Traverse left subtree
            yield from self._inorder_traversal(node.left)
            # Visit current node
            yield node.value
            # Traverse right subtree
            yield from self._inorder_traversal(node.right)


# Example 5: Using Python's Generator (Pythonic way)
def fibonacci_iterator(n: int) -> TypingIterator[int]:
    """
    Generator function that yields Fibonacci numbers.
    
    This is the most Pythonic way to create iterators!
    
    Args:
        n: Number of Fibonacci numbers to generate
        
    Yields:
        Fibonacci numbers
    """
    a, b = 0, 1
    count = 0
    
    while count < n:
        yield a
        a, b = b, a + b
        count += 1


# Example usage
def demonstrate_iterator_pattern():
    """Demonstrate the iterator pattern with practical examples."""
    
    print("=" * 70)
    print("ITERATOR PATTERN DEMONSTRATION")
    print("=" * 70)
    print()
    
    # Example 1: Music Playlist
    print("Example 1: Music Playlist Iterator\n")
    
    playlist = Playlist("My Favorites")
    playlist.add_song("Bohemian Rhapsody", "Queen", 354)
    playlist.add_song("Stairway to Heaven", "Led Zeppelin", 482)
    playlist.add_song("Hotel California", "Eagles", 391)
    playlist.add_song("Imagine", "John Lennon", 183)
    
    print(f"🎵 {playlist.name} ({len(playlist)} songs)\n")
    
    # Iterate using for loop (Python's iterator protocol)
    for song in playlist:
        print(f"   ♪ {song}")
    
    print()
    print("-" * 70)
    print()
    
    # Example 2: Book Collection with Multiple Iterators
    print("Example 2: Book Collection (Multiple Iterator Types)\n")
    
    library = BookCollection()
    library.add_book("1984", "George Orwell", 1949)
    library.add_book("To Kill a Mockingbird", "Harper Lee", 1960)
    library.add_book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    library.add_book("Pride and Prejudice", "Jane Austen", 1813)
    library.add_book("The Catcher in the Rye", "J.D. Salinger", 1951)
    
    print("📚 Library Collection\n")
    
    print("Sorted by Year (oldest first):")
    for book in library.iter_by_year():
        print(f"   📖 {book}")
    print()
    
    print("Sorted by Author:")
    for book in library.iter_by_author():
        print(f"   📖 {book}")
    print()
    
    print("Sorted by Title:")
    for book in library.iter_by_title():
        print(f"   📖 {book}")
    
    print()
    print("-" * 70)
    print()
    
    # Example 3: Custom Range Iterator
    print("Example 3: Custom Range Iterator\n")
    
    print("Numbers 0 to 9:")
    for num in CustomRange(0, 10):
        print(f"   {num}", end=" ")
    print("\n")
    
    print("Even numbers 0 to 20:")
    for num in CustomRange(0, 21, 2):
        print(f"   {num}", end=" ")
    print("\n")
    
    print("Countdown from 10 to 1:")
    for num in CustomRange(10, 0, -1):
        print(f"   {num}", end=" ")
    print("\n")
    
    print()
    print("-" * 70)
    print()
    
    # Example 4: Binary Tree Iterator
    print("Example 4: Binary Tree Iterator (In-order Traversal)\n")
    
    tree = BinaryTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    
    print(f"Inserting values: {values}")
    for value in values:
        tree.insert(value)
    
    print("\nIn-order traversal (sorted):")
    for value in tree:
        print(f"   {value}", end=" ")
    print("\n")
    
    print()
    print("-" * 70)
    print()
    
    # Example 5: Generator Function (Most Pythonic)
    print("Example 5: Fibonacci Generator (Pythonic Iterator)\n")
    
    print("First 15 Fibonacci numbers:")
    for i, fib in enumerate(fibonacci_iterator(15), 1):
        print(f"   F({i:2d}) = {fib:5d}")
    
    print()
    print("=" * 70)


# Benefits and Drawbacks:
"""
✅ BENEFITS:
1. Single Responsibility: Traversal logic separated from collection
2. Uniform Interface: Same way to traverse different collections
3. Multiple Iterators: Can have multiple traversals simultaneously
4. Lazy Evaluation: Items generated on-demand (memory efficient)
5. Simplified Collection: Collection doesn't need to expose internals
6. Open/Closed: Easy to add new traversal methods

❌ DRAWBACKS:
1. Overkill for Simple Collections: Python's built-in iteration is often enough
2. Extra Classes: Requires additional iterator classes
3. Performance Overhead: May be slower than direct access
4. State Management: Need to maintain iteration state

💡 WHEN TO USE:
- Custom collections with complex structures
- Multiple ways to traverse the same collection
- Need to hide internal implementation
- Want lazy evaluation for large datasets
- Implementing pagination or streaming

🎯 PYTHON-SPECIFIC FEATURES:
1. Iterator Protocol: __iter__() and __next__()
2. Generators: Most Pythonic way (use 'yield')
3. Generator Expressions: (x for x in range(10))
4. itertools module: Powerful iterator tools
5. Built-in iterables: lists, tuples, strings, dicts, etc.

🌟 PYTHONIC ALTERNATIVES:
Instead of implementing full iterator classes, use:
- Generators (yield keyword) - Most common
- Generator expressions - For simple cases
- itertools module - For advanced iteration
- List comprehensions - For simple transformations

EXAMPLE - Generator vs Iterator Class:

# Iterator Class (verbose)
class SquareIterator:
    def __init__(self, n):
        self.n = n
        self.i = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        result = self.i ** 2
        self.i += 1
        return result

# Generator (Pythonic)
def squares(n):
    for i in range(n):
        yield i ** 2

Both do the same thing, but generator is much simpler!

🔧 BEST PRACTICES:
1. Use generators for simple iterators
2. Implement __iter__() and __next__() for complex collections
3. Always raise StopIteration when done
4. Consider using itertools for advanced operations
5. Make iterators lazy when possible (don't compute all at once)

🌟 REAL-WORLD USES:
- Database result sets (paginated queries)
- File reading (line by line)
- API pagination
- Stream processing
- Tree/graph traversals
- Custom data structures
"""


if __name__ == "__main__":
    demonstrate_iterator_pattern()