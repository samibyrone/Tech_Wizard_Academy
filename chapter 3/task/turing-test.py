# Simple Turing Test Medical Bot

problem = input("What is your problem? ")

answer = input("Have you had this problem before (yes or no)? ")

if answer.lower() == "yes":
    print("Well, you have it again.")
else:
    print("Well, you have it now.")


print("")
print("")




# Full Mini Project Code (Student Version)

name = input("What is your name? ")
print(f"Hello {name}, I will try to help you.")
print("")


print(f"{name}, I am MedBot 🤖")
print("I help diagnose simple problems.\n")

problem = input("What is your problem? ").lower()
history = input("Have you had this problem before (yes or no)? ").lower()

if history == "yes":
    print("Well, you have it again.")
else:
    print("Well, you have it now.")

print("\nDiagnosis:")

if "head" in problem or "headache" in problem:
    print("You may be experiencing a headache.")
elif "stomach" in problem:
    print("This may be a stomach-related issue.")
elif "fever" in problem:
    print("You might have a fever.")
elif "cough" in problem:
    print("You may have a cough or cold.")
elif "tooth-ache" in problem:
    print("You may have a ache in your teeth.")
else:
    print("I am not sure what the problem is.")

print("\nThank you for using MedBot 🤖")
