def seconds_since_midnight(hour, minute, second):
    hour_in_seconds = hour * 3600
    minute_in_seconds = minute * 60
    total_seconds = hour_in_seconds + minute_in_seconds + second
    print("Seconds since midnight:", total_seconds)


hour = int(input("Enter hour (0–23): "))
minute = int(input("Enter minute (0–59): "))
second = int(input("Enter second (0–59): "))

seconds_since_midnight(hour, minute, second)


print()
print()


def seconds_since_midnight(hour, minute, second):
    return (hour * 3600) + (minute * 60) + second

hour = int(input("Hour: "))
minute = int(input("Minute: "))
second = int(input("Second: "))

total = seconds_since_midnight(hour, minute, second)
print("Seconds since midnight:", total)
