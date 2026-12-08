#E-MAIL SLICER PROGRAM
e_mail=input("Enter the e-mail:")     #nimra123@gmail.com
index=e_mail.index("@")
username=e_mail[:index]
domain=e_mail[index+1:]
print(f"Your Username is: {username}and Domain is: {domain}")