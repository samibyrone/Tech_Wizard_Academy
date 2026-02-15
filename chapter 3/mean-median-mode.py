# EXAMPLE 1
# 1️⃣ Mean (Average)

numbers = [4, 8, 6, 10, 12]
mean = sum(numbers) / len(numbers)
print("Mean:", mean)
print("")


# EXAMPLE 2
# 2️⃣ Median (Middle Value)

numbers = [4, 8, 6, 10, 12]
numbers.sort()
n = len(numbers)

if n % 2 == 1:
    median = numbers[n // 2]
else:
    median = (numbers[n//2 - 1] + numbers[n//2]) / 2

print("Median:", median)
print("")


# EXAMPLE 3
# 3️⃣ Mode (Most Frequent Number)

import statistics

numbers = [4, 8, 6, 8, 12]
mode = statistics.mode(numbers)
print("Mode:", mode)
print("")



# EXAMPLE 4
# Using Mean, Median, Mode Together

import statistics

numbers = [4, 8, 6, 8, 12] 

mean = sum(numbers) / len(numbers)
median = statistics.median(numbers)
mode = statistics.mode(numbers)

print(f"Mean: {mean}, Median: {median}, Mode: {mode}")
print("")




# Classroom Activity 🏫

# Activity:
# Give students a list of numbers:

[3, 7, 7, 2, 9, 3, 7]

# Ask them to calculate:
# Mean, Median, Mode
# They can do it by hand first, then verify using Python.


# Mini Project 🎯
# 🎮 Mini Project: Student Scores Analyzer

# Requirements:
# Ask the user to enter 5 test scores
# Calculate Mean, Median, Mode
# Display results nicely

import statistics

scores = []

for i in range(5):
    score = int(input(f"Enter score {i+1}: "))
    scores.append(score)

mean = sum(scores) / len(scores)
median = statistics.median(scores)
mode = statistics.mode(scores)

print(f"Mean: {mean}, Median: {median}, Mode: {mode}")
