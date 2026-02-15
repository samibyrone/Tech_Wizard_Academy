def iteration_order_table(rows, cols):
    # Create empty 2D list
    table = [[0 for col in range(cols)] for row in range(rows)]
    
    count = 1
    
    # Fill the table with processing order
    for row in range(rows):
        for col in range(cols):
            table[row][col] = count
            count += 1
    
    # Display column headings
    print("     ", end="")
    for col in range(cols):
        print(f"{col:^5}", end="")
    print()
    
    # Display rows with row headings
    for row in range(rows):
        print(f"{row:^5}", end="")
        for col in range(cols):
            print(f"{table[row][col]:^5}", end="")
        print()
