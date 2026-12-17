
# GRADE CALCULATOR

#OPTIONS

print("----Grade Calculator----")
print("1. Calculate Percentage")
print("2. Calculate Final Grade")
print("3. Calculate GPA")
print("4. Calculate CGPA")
print("5. Calculate Required Marks")
print("6. Exit ")
while True:

  # DISPLAY MENU HERE:

  choice= int(input("Enter a choice: "))

  if choice==1:

  # MARKS TO PERCENTAGE:

    obtained_marks= int(input("Enter your Obtained Marks: "))
    total_marks=int(input("Enter your Total Marks: "))
    percentage= (obtained_marks/total_marks)*100
 
    print("Your percentage is: ",percentage)
    
  elif choice==2:

  # PERCENTAGE TO GRADE CALCULATOR:

    percentage=float(input("Enter your Percentage:"))
    print(percentage)

    if percentage >= 85:
     grade = "A"
    elif percentage >= 60:
     grade = "B"
    else:
     grade = "C"

    print("Your Final Grade is:", grade)
   

  elif choice==3:

  # GPA CALCULATOR

    grade_points=int(input("Enter the sum of ur grade points: "))
    number_of_subjects=int(input("Enter total number of subjects: "))
    gpa= (grade_points/number_of_subjects)
    print("Your GPA is: ", gpa)

  elif choice==4:

  # CGPA CALCULATOR
   
   sgpa_list = []
   sgpa_list = eval(input("Enter your SGPA values: "))

   cgpa= (sum(sgpa_list)/len(sgpa_list))
   
   print("Your CGPA is: ", cgpa)

  elif choice==5:

  # REQUIRED MARKS CALCULATOR:
   
   total_marks= int(input("Enter your total_marks: "))
   target_percentage= int(input("Enter your target_percentage: "))
   marks_obtained= int(input("Enter your obtained_marks: "))
   target_marks= (target_percentage*total_marks)/100
   required_marks= target_marks - marks_obtained

   print("Your required_marks is: ", required_marks)
  
  elif choice == 6:

  #EXITING:

    print("Exiting Grade Calculator. Goodbye! ")
    break

  else:
    print("Invalid choice. Please select between 1 and 6. ")





























































































 