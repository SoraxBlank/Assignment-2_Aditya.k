i = 1
while i <= 5:
    print(i)
    i += 1
else:
    print("While loop completed without break")

j = 1
while j <= 5:
    if j == 3:
        print("Found 3, breaking")
        break
    j += 1
else:
    print("This will not print because of break")
