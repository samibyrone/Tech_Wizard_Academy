import datetime

def date_and_time():
    now = datetime.datetime.today()
    print(now.strftime("%Y-%m-%d %H:%M:%S"))

date_and_time()

print()
print()


# ✅ Mini Date & Time Utility (Simple & Practical)
def show_date_and_time():
    print("Current date and time :", datetime.datetime.today())

def show_date_only():
    today = datetime.date.today()
    print("Current date:", today)

def show_time_only():
    now = datetime.datetime.now().time()
    print("Current time:", now)

def seconds_since_midnight():
    now = datetime.datetime.now()
    total_seconds = now.hour * 3600 + now.minute * 60 + now.second
    print("Seconds since midnight:", total_seconds)


while True:
    print("\n--- Date & Time Utility ---")
    print("1. Show current date and time")
    print("2. Show date only")
    print("3. Show time only")
    print("4. Show seconds since midnight")
    print("5. Exit")
    print()

    choice = input("Choose an option (1–5): ")
    print()

    if choice == "1":
        show_date_and_time()
    elif choice == "2":
        show_date_only()
    elif choice == "3":
        show_time_only()
    elif choice == "4":
        seconds_since_midnight()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1–5.")


print()
print()
print()


# ✅ Extended Date & Time Utility with 12hrs and 24hrs format (Complete)
def show_date_and_time():
    print("Current date and time:", datetime.datetime.now())

def show_12_24_hour_format():
    now = datetime.datetime.now()
    print("24-hour format:", now.strftime("%H:%M:%S"))
    print("12-hour format:", now.strftime("%I:%M:%S %p"))

def time_difference():
    print("\nEnter first time")
    h1 = int(input("Hour: "))
    m1 = int(input("Minute: "))
    s1 = int(input("Second: "))

    print("\nEnter second time")
    h2 = int(input("Hour: "))
    m2 = int(input("Minute: "))
    s2 = int(input("Second: "))

    time1 = datetime.timedelta(hours=h1, minutes=m1, seconds=s1)
    time2 = datetime.timedelta(hours=h2, minutes=m2, seconds=s2)

    difference = abs(time2 - time1)
    print("Time difference:", difference)

def days_between_dates():
    print("\nEnter first date")
    y1 = int(input("Year: "))
    m1 = int(input("Month: "))
    d1 = int(input("Day: "))

    print("\nEnter second date")
    y2 = int(input("Year: "))
    m2 = int(input("Month: "))
    d2 = int(input("Day: "))

    date1 = datetime.date(y1, m1, d1)
    date2 = datetime.date(y2, m2, d2)

    difference = abs(date2 - date1)
    print("Days between dates:", difference.days)

while True:
    print("\n--- Extended Date & Time Utility ---")
    print("1. Show current date and time")
    print("2. Show 12-hour and 24-hour format")
    print("3. Time difference between two times")
    print("4. Days between two dates")
    print("5. Exit")

    choice = input("Choose an option (1–5): ")

    if choice == "1":
        show_date_and_time()
    elif choice == "2":
        show_12_24_hour_format()
    elif choice == "3":
        time_difference()
    elif choice == "4":
        days_between_dates()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
