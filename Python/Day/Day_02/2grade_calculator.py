print("---- Student Grade Calculator ----")

name = input("Enter your name: ")

physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))
maths = float(input("Enter Maths marks: "))

total = physics + chemistry + maths
average = total / 3

print("\nStudent:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 50:
    grade = "C"
else:
    grade = "D"

print("Grade:", grade)