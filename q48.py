for i in range(1, 6):
    print(i)
else:
    print("For loop completed without break")

for i in range(1, 6):
    if i == 3:
        print("Found 3, breaking")
        break
else:
    print("This will not print because of break")
