"""
Inventory Algorithms for Retail Store System

This module provides efficient search and sort algorithms for managing a retail store's inventory
with thousands of products. Each product has attributes: product_id, name, price, stock_quantity.

Recommended Algorithms and Justifications:

| Operation          | Recommended Algorithm | Justification |
|--------------------|-----------------------|---------------|
| Search by ID      | Binary Search         | O(log N) time complexity, efficient for datasets of thousands of items. Requires the inventory list to be sorted by product_id. Suitable for unique IDs and quick lookups. |
| Search by Name    | Binary Search         | O(log N) time complexity, efficient for datasets of thousands of items. Requires the inventory list to be sorted by name. Assumes names are unique or returns the first match. |
| Sort by Price     | Merge Sort            | O(N log N) time complexity, stable sorting algorithm. Efficient for large datasets (thousands of items), suitable for stock analysis where order matters. |
| Sort by Quantity  | Merge Sort            | O(N log N) time complexity, stable sorting algorithm. Efficient for large datasets, good for analyzing stock levels. |

Justifications based on:
- Dataset size: Thousands of products (N ≈ 1000-10000), where O(N log N) and O(log N) are highly efficient.
- Update frequency: Assumed moderate; if updates are frequent, sorting on demand is acceptable. For even faster searches, hash tables could be used but require more memory.
- Performance requirements: Quick search (log N) and sort (N log N) for real-time analysis.
"""

from collections import namedtuple

# Define Product as a namedtuple for simplicity
Product = namedtuple('Product', ['product_id', 'name', 'price', 'stock_quantity'])

def merge_sort(arr, key_func):
    """
    Sorts an array using the Merge Sort algorithm based on a key function.

    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid], key_func)
    right_half = merge_sort(arr[mid:], key_func)

    return merge(left_half, right_half, key_func)

def merge(left, right, key_func):
    """
    Merges two sorted arrays into a single sorted array based on key_func.
    """
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if key_func(left[left_index]) <= key_func(right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged

def binary_search(arr, target, key_func):
    """
    Performs binary search on a sorted list to find the target based on key_func.

    Returns the index if found, else -1.
    Time Complexity: O(log n)
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        mid_val = key_func(arr[mid])
        if mid_val == target:
            return mid
        elif mid_val < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

def search_product_by_id(inventory, product_id):
    """
    Searches for a product by ID in a sorted inventory list (sorted by product_id).

    Args:
        inventory (list[Product]): Sorted list of products.
        product_id (str or int): The product ID to search for.

    Returns:
        Product or None: The product if found, else None.
    """
    index = binary_search(inventory, product_id, lambda p: p.product_id)
    return inventory[index] if index != -1 else None

def search_product_by_name(inventory, name):
    """
    Searches for a product by name in a sorted inventory list (sorted by name).

    Args:
        inventory (list[Product]): Sorted list of products.
        name (str): The product name to search for.

    Returns:
        Product or None: The product if found, else None.
    """
    index = binary_search(inventory, name, lambda p: p.name)
    return inventory[index] if index != -1 else None

def sort_products_by_price(inventory):
    """
    Sorts the inventory by price using merge sort.

    Args:
        inventory (list[Product]): List of products.

    Returns:
        list[Product]: Sorted list by price.
    """
    return merge_sort(inventory, lambda p: p.price)

def sort_products_by_quantity(inventory):
    """
    Sorts the inventory by stock quantity using merge sort.

    Args:
        inventory (list[Product]): List of products.

    Returns:
        list[Product]: Sorted list by stock_quantity.
    """
    return merge_sort(inventory, lambda p: p.stock_quantity)

# Example usage
if __name__ == "__main__":
    # Sample inventory
    inventory = [
        Product(1, "Apple", 1.50, 100),
        Product(2, "Banana", 0.75, 200),
        Product(3, "Cherry", 2.00, 50),
        Product(4, "Date", 3.00, 75),
    ]

    # Sort by price for search
    sorted_by_price = sort_products_by_price(inventory)
    print("Sorted by price:")
    for product in sorted_by_price:
        print(f"  Product ID: {product.product_id}, Name: {product.name}, Price: {product.price}, Quantity: {product.stock_quantity}")

    # Sort by quantity
    sorted_by_quantity = sort_products_by_quantity(inventory)
    print("\nSorted by quantity:")
    for product in sorted_by_quantity:
        print(f"  Product ID: {product.product_id}, Name: {product.name}, Price: {product.price}, Quantity: {product.stock_quantity}")

    # Search by ID (assuming sorted by ID)
    sorted_by_id = merge_sort(inventory, lambda p: p.product_id)
    product = search_product_by_id(sorted_by_id, 2)
    print(f"\nProduct by ID 2: Product ID: {product.product_id}, Name: {product.name}, Price: {product.price}, Quantity: {product.stock_quantity}" if product else "Product not found")

    # Search by name (assuming sorted by name)
    sorted_by_name = merge_sort(inventory, lambda p: p.name)
    product = search_product_by_name(sorted_by_name, "Banana")
    print(f"Product by name Banana: Product ID: {product.product_id}, Name: {product.name}, Price: {product.price}, Quantity: {product.stock_quantity}" if product else "Product not found")
