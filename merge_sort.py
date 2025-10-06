def merge_sort(arr):
    """
    Sorts an array using the Merge Sort algorithm.

    Merge Sort is a divide-and-conquer algorithm that divides the array into two halves,
    recursively sorts each half, and then merges the sorted halves.

    Time Complexity: O(n log n) - The array is divided into halves (log n levels) and each level
    involves merging elements (O(n) work per level).

    Space Complexity: O(n) - Additional space is used for the temporary arrays during merging.
    """
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    # Merge the sorted halves
    return merge(left_half, right_half)

def merge(left, right):
    """
    Merges two sorted arrays into a single sorted array.
    """
    merged = []
    left_index = 0
    right_index = 0

    # Compare elements from both arrays and add the smaller one to merged
    while left_index < len(left) and right_index < len(right):
        if left[left_index] < right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    # Add remaining elements from left array
    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    # Add remaining elements from right array
    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged

def binary_search(arr, target):
    """
    Performs binary search on a sorted list to find the target element.

    Args:
        arr (list): A sorted list of elements.
        target: The element to search for.

    Returns:
        int: The index of the target element if found, otherwise -1.

    Time Complexity:
        Best Case: O(1) - The target is found at the middle element immediately.
        Average Case: O(log n) - The search space is halved each step.
        Worst Case: O(log n) - The target is not found or found at the last step.

    Space Complexity:
        O(1) - Uses constant extra space.
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# Example usage
if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]
    print("Original array:", arr)
    sorted_arr = merge_sort(arr)
    print("Sorted array:", sorted_arr)

    # Test binary_search function
    target = 43
    index = binary_search(sorted_arr, target)
    if index != -1:
        print(f"Element {target} found at index {index} in the sorted array.")
    else:
        print(f"Element {target} not found in the sorted array.")
