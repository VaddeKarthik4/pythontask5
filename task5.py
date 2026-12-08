#1
student = {
    "name": "Raju",
    "age": 24,
    "marks": 85
}

print(student["marks"])

#2
student = {
    "name": "Anita",
    "marks": 90
}

print(student.get("section", "Section not assigned"))

#3
student = {
    "name": "Meena",
    "age": 21,
    "marks": 88
}

print(student.keys())
print(student.values())
print(student.items())

#4
student = {
    "name": "Arun",
    "marks": 78
}

student["city"] = "Hyderabad"

print(student)

#5
student = {
    "name": "Raju"
}

student.setdefault("section", "A")
print(student)

student.setdefault("section", "B")
print(student)

#6
student = {
    "name": "Anita",
    "marks": 82
}

print("Before correction:", student)

student["marks"] = 92

print("After correction:", student)

#7
student = {
    "name": "Meena",
    "marks": 88
}

student.update({"marks": 95, "section": "B"})

print(student)

#8
student = {
    "name": "Raju",
    "marks": 85,
    "section": "A",
    "city": "Hyderabad"
}

del student["section"]

print(student)

#9
student = {
    "name": "Raju",
    "marks": 85,
    "section": "A",
    "city": "Hyderabad"
}

removed = student.pop("marks")

print("Removed value:", removed)
print("Remaining record:", student)

#10
student = {
    "name": "Raju",
    "marks": 85,
    "section": "A",
    "city": "Hyderabad"
}

removed = student.popitem()

print("Removed pair:", removed)
print("Remaining record:", student)

#11
student = {
    "name": "Raju",
    "marks": 85,
    "section": "A",
    "city": "Hyderabad"
}

student.clear()

print(student)
print(len(student))

#12
names = ["Raju", "Anita", "Raju", "Arun", "Anita"]

unique_names = set(names)

print("Total registrations:", len(names))
print("Unique names:", len(unique_names))

#13
names = set()

names.add("Kiran")
names.add("Kiran")

print(names)
print(len(names))

#14
names = {"Raju", "Anita", "Arun"}

print("Anita" in names)
print("Meena" in names)

#15
names = {"Raju", "Anita"}

names.update(["Meena", "John", "Raju"])

print(names)
print(len(names))

#16
names = {"Raju", "Anita", "Arun"}

names.remove("Arun")
names.add("Varun")

print("Arun present:", "Arun" in names)
print("Varun present:", "Varun" in names)

#17
items = {"pen", "pencil", "eraser"}

items.remove("pencil")

print(items)

#18
cities = {"Delhi", "Pune", "Kochi"}

print("Before:", len(cities))

cities.discard("Mumbai")

print("After:", len(cities))
print(cities)

#19
files = {"notes.txt", "report.pdf", "photo.png"}

removed = files.pop()

print("Removed file:", removed)
print("Remaining files:", files)

#20
colors = {"red", "green", "blue"}

colors.clear()

print(colors)
print(len(colors))