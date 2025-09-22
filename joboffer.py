name=input("Enter your full name                       :")
ID=int(input("Enter your previous ID                   :"))
com=input("Enter your previous company name            :")
exp=int(input("Enter the years of experience           :"))
sal=int(input("Enter the salary you want               :"))
work=input("Enter the post was assigned in your company:")
print(" ")
print(" ")

if exp>=3:
    print("WELCOME TO AMAZON!!!")
    print("Employee Name         :",name)
    print("Employee new I.D.     :",ID-456464)
    print(name,",Congratulations!you can join from tomorrow")
    print("Your monthly salary is:",sal-185000)
else:
    print("You are NOT eligible in our company..candidate must have atleast 3 years of experience,Try Again")
    print("THANK YOU, VISIT AGAIN")
if work==["Assistant" or "Manager" or "Senior Assistant" or "Fresher" or "Receptionist" ]:
    print("WELCOME")
elif work=="Assistant":
    print("You are assigned as a Senior Assistant")
elif work=="Manager":
    print("You are assigned as a Senior Manager")
elif work=="Senior Assistant":
    print("You are assigned as a Manager")
elif work=="Fresher":
    print("You are assigned as an Assistant")
elif work=="Receptionist":
    print("You are assigned as a Clerk")
else:
    print("INVALID")
