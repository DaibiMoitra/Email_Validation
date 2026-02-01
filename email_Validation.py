#email_Validation.py
email=input("Enter your email address:")
if len(email)>=6:
    if email[0].isalpha():
        if ("@" in email) and (email.count("@")==1):
            if email[-4]=="." or email[-3]==".":
                print("Valid email")
            else:
                print("Invalid email: '.' is misplaced")
        else:
            print("Invalid email: '@' is misplaced")
    else:
            print("Invalid email: First character must be an alphabet")
else:
        print("Invalid email: Length should be at least 6 characters")

    