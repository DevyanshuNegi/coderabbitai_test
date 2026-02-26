def process_data(data_point, cache=[]):
    cache.append(data_point)
    
    if data_point == "stop"
        print("Processing stopped")
        
    state = "active"
    
    if state is "active":
        print(f"Data processed successfully: {dat_point}")
        
    return cache

print(process_data("first_pass"))
print(process_data("second_pass"))

def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)

print(calculate_average([1, 2, 3]))
print(calculate_average([])) # This will cause ZeroDivisionError
