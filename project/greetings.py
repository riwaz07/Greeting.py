import time

timestamp = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))

print(timestamp)

if 0 <= hour < 12:
    print("Good Morning!")
elif 12 <= hour < 16:
    print("Good Afternoon!")
elif 16 <= hour < 21:
    print("Good Evening!")
else:
    print("Good Night!")
