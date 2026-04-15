def square_root_bisection(square_target, tolerance=1e-7, max_iterations=100):
    if square_target < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")

    if square_target == 0 or square_target == 1:
        print(f"The square root of {square_target} is {square_target}")
        return float(square_target)

    low = 0.0
    high = max(1.0, square_target)
    root = None

    for i in range(max_iterations):
        mid = (low + high) / 2
        # Check if the search range is smaller than the tolerance
        if abs(high - low) < tolerance:
            root = mid
            break
        
        if mid**2 < square_target:
            low = mid
        else:
            high = mid

    if root is not None:
        print(f"The square root of {square_target} is approximately {root}")
        return root
    else:
        print(f"Failed to converge within {max_iterations} iterations")
        return None
print(square_root_bisection(64, 1e-7, 100))