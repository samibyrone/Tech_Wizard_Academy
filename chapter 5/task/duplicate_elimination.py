def smart_cleaner(data, descending=False, keep_order=False):    
    if not isinstance(data, list):
        print("Error: Input must be a list.")
        return
    
    unique_values = []
    duplicate_count = 0
    
    for item in data:
        if item not in unique_values:
            unique_values.append(item)
        else:
            duplicate_count += 1
    
    if not keep_order:
        try:
            unique_values.sort(reverse=descending)
        except TypeError:
            print("Error: Cannot sort mixed data types.")
            return
    
    print("Original list:", data)
    print("Cleaned list:", unique_values)
    print("Duplicates removed:", duplicate_count)
    print("-" * 40)

# Example usage with sample data
if __name__ == "__main__":
    sample_data = [1, 2, 3, 2, 4, 1, 5, 3, 6]
    smart_cleaner(sample_data)
