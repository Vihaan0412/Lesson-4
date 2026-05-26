print("Enter Marks Obtained in 3 Subjects:  ")
Math = int(input("Maths: "))
Science = int(input("Science:  "))
SST = int(input("SST:  "))

sum = Math+SST+Science
print("sum = ",sum)

perc = (sum/300)*100

print("Percentage= ", int(perc), end="%")
