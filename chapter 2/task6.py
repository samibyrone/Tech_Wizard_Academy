number = int(input("Enter a five-digit integer: "))

digit1 = number // 10000
digit2 = (number // 1000) % 10
digit3 = (number // 100) % 10
digit4 = (number // 10) % 10
digit5 = number % 10

print(digit1, "   ", digit2, "   ", digit3, "   ", digit4, "   ", digit5)




# PSUEDOCODE
# START

# INPUT number

# SET digit1 = number DIV 10000
# SET digit2 = (number DIV 1000) MOD 10
# SET digit3 = (number DIV 100) MOD 10
# SET digit4 = (number DIV 10) MOD 10
# SET digit5 = number MOD 10

# OUTPUT digit1, three spaces, digit2, three spaces, digit3, three spaces, digit4, three spaces, digit5

# END
