def binary_search(x, y):
    """
    Binary search to find the leftmost position where x[i] <= y[i]
    
    Args:
        x: sorted list/array
        y: sorted list/array (same length as x)
    
    Returns:
        The leftmost index where x[i] <= y[i]
    """
    left = 0
    right = len(x)
    
    while left < right:
        mid = (left + right) // 2
        
        if x[mid] > y[mid]:
            left = mid + 1
        else:
            right = mid
    
    return left


# Example usage
if __name__ == "__main__":
    # Example 1: Find where x[i] <= y[i]
    x = [1, 3, 5, 7, 9]
    y = [2, 4, 6, 8, 10]
    
    result = binary_search(x, y)
    print(f"x = {x}")
    print(f"y = {y}")
    print(f"Result index: {result}")
    print(f"x[{result}] = {x[result] if result < len(x) else 'N/A'}, y[{result}] = {y[result] if result < len(y) else 'N/A'}")
    
    # Example 2: All x[i] > y[i]
    x2 = [10, 20, 30, 40, 50]
    y2 = [1, 2, 3, 4, 5]
    result2 = binary_search(x2, y2)
    print(f"\nx2 = {x2}")
    print(f"y2 = {y2}")
    print(f"Result index: {result2}")
    
    # Example 3: All x[i] <= y[i]
    x3 = [1, 2, 3, 4, 5]
    y3 = [10, 20, 30, 40, 50]
    result3 = binary_search(x3, y3)
    print(f"\nx3 = {x3}")
    print(f"y3 = {y3}")
    print(f"Result index: {result3}")

