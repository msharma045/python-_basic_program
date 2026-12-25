
print(":=== STUDENT REPORT CARD ===:")

name=input("Enter Student Name:")
roll=input("Enter Roll Number:")

sub1=int(input("Enter the math marks out of 100=:"))
sub2=int(input("Enter the science marks out of 100=:"))
sub3=int(input("Enter the hindi marks out of 100=:"))
sub4=int(input("Enter the english marks out of 100=:"))
sub5=int(input("Enter the biology marks out of 100=:"))

total=sub1+sub2+sub3+sub4+sub5
percentage=total/500*100

print("\n=== REPORT CARD ====")

print("Student Name:",name)
print("Roll Number:",roll)
print("Marks in math=:",sub1)
print("Marks in science=:",sub2)
print("Marks in hindi=:",sub3)
print("Marks in english=:",sub4)
print("Marks in biology=:",sub5)

print("Total marks:",total,"OUT OF /500")
print("Percentage:",percentage,"%")

if min(sub1,sub2,sub3,sub4,sub5)<33:
    grade="F"
    result="Fail"

elif percentage>=60:
    grade="A"
    result="Pass"

elif percentage>=50:
    grade="B"
    result="Pass"

elif percentage>=33:
    grade="C"
    result="Pass"

else:
    grade="F"
    result="Fail"

print("Grade=:",grade)
print("Result=:",result)

print(":=== (THANK YOU SO MUCH) ===:")


output=

:=== STUDENT REPORT CARD ===:

Enter Student Name: Rahul
Enter Roll Number: 101
Enter the math marks out of 100=: 80
Enter the science marks out of 100=: 75
Enter the hindi marks out of 100=: 90
Enter the english marks out of 100=: 85
Enter the biology marks out of 100=: 70

=== REPORT CARD ====

Student Name: Rahul
Roll Number: 101
Marks in math=: 80
Marks in science=: 75
Marks in hindi=: 90
Marks in english=: 85
Marks in biology=: 70

Total marks: 400 OUT OF /500
Percentage: 80.0 %

Grade=: A
Result=: Pass

:=== (THANK YOU SO MUCH) ===:
