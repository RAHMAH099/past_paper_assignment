# # 2. (i). Given the following students details and marks: Enter these details from the keyboard 
# # (  Student name=Gloria Arinda, Student Number= SEP23/BCS/088U/F, Programming=90, Data 
# # Science= 87,Computer applications=77). Calculate the average mark and print the answer in 3 
# # decimal places.  Display full details of the student 
# student_name = input("Enter student name: ")
# student_number = input("Enter student number: ")
# programming = int(input("Enter Programming mark: "))
# data_science = float(input("Enter Data Science mark: "))
# computer_applications = float(input("Enter Computer Applications mark: "))
# average = (programming + data_science + computer_applications) / 3

# print("Name:", student_name)
# print("Student Number:", student_number)
# print("Programming:", programming)
# print("Data Science:", data_science)
# print(f"Computer Applications:{computer_applications:.0f}")
# print(f" The Average Mark :{average:.3f}")
 
# 2. (ii)  A car's miles per gallon can be calculated with the following formula. Write a program 
# that asks the user for the number of miles driven and gallons used. It should calculate the car's 
# miles-per-gallons-used and display the result MPG = milesDriven / gallonsOfGasUsed (10 
# milesDriven = float(input("Enter miles driven: "))
# gallonsOfGasUsed = float(input("Enter gallons used: "))
# mpg = milesDriven / gallonsOfGasUsed
# print(f"MPG:{mpg:.4f}")

# print("Miles per gallon (MPG):", mpg)
# 2. (iii) Write a Python program to print all the numbers from 1 to 100 that are not divisible by 2   
# ( 5 marks)
for number in range(1, 101):
    if number % 2 != 0:
       print(number)

