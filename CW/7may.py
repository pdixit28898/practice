# # name="dev"
# # if name:
# #    print("name is provided")
# # else:
# # #    print("name not provided")
# # num1=20


student_name=int(input("Enter your name: "))
roll_number=int(input("Enter your roll number: "))
pre_marks=int(input("enter your pre_mark: "))
if pre_marks>400:
   print("Passed in pre and eligible for main")
   mains=int(input("Enter your mains marks=: "))
   if mains>600:
      print("Qualified in mains and eligible for interview")
      interview=input("Enter your interview status: ")
      if interview=="pass":
         print(f"""congratulations {student_name} , you are selected as an IAS.
         
         🥳🥳🥳🥳🥳🥳🥳🥳🥳""")
      else:
          print("Not qualified, Better luck next time")
   else:
       print("not cleared mains, better luck next time")
else:
    print("not qualified in pre, better luck next time")

# student_name=input("Enter your name: ")
# roll_number=int(input("Enter your roll number: "))
# pre_marks=int(input("enter your pre_mark: "))
# if pre_marks>400:
#    print("Passed in pre, qualified for mains")
#    e
# else:
#    print("ppppp")
