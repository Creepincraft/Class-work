#Program that gets trainers names and displays trainees and the categories they fall into

newMembers05 = 0
newMembers610 = 0
newMembers1115 = 0
names = []
numbers = []
#Example input:James 5 Jane 3 Julian 15...
data = input("Enter names of trainers and how many they recruited\n")
x = 1
for d in data.split(" "):
    if (x % 2 == 1):
        names.append(d)
    else:
        numbers.append(int(d))
    
    x += 1
for num in numbers:
    if num < 6: 
        newMembers05 += 1
    if num > 5 and num < 11:
        newMembers610 += 1
    elif num > 10 and num < 16:
        newMembers1115 += 1
print("The number of trainers between 0-5 trainees: ", newMembers05)
print("The number of trainers between 6-10 trainees: ", newMembers610)
print("The number of trainers between 11-15 trainees: ", newMembers1115)