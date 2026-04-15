def number_pattern(n):
    if not isinstance(n, int):
        return "Argument must be an integer value."
    
    if n < 1:
        return "Argument must be an integer greater than 0."
    
    return " ".join(str(i) for i in range(1, n + 1))

print(number_pattern(4))      # 1 2 3 4
print(number_pattern(7))      # 1 2 3 4 5 6 7
print(number_pattern(-1))     # Argument must be an integer greater than 0.
print(number_pattern("abc"))  # Argument must be an integer value.