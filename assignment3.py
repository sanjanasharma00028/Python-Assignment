stu_name=input("Enter your name:")
stu_rollno=input("Enter you roll no:")
m1=float(input("Enter marks in Subject 1:"))
m2=float(input("Enter marks in Subject 2:"))
m3=float(input("Enter marks in Subject 3:"))
total=m1+m2+m3
average=total/3
percentage=(total/300)*100 #(obtained marks/total marks)*100
highest=max(m1,m2,m3)
lowest=min(m1,m2,m3)
difference=highest-lowest
print("\nSTUDENT MARKS CALCULATOR")
print("\nName:\t",stu_name)
print("Roll No:\t",stu_rollno)
print("Total Marks:\t",total)
print("Average Marks:\t",average)
print("Percentage:\t",percentage)
print("Difference between highest and lowest marks:\t",difference)
