'''
TASK 1:
ceate a variable 'password'
prompt the user to input a password
create another variable 'confirm_password'
confirm both passwords, if the match, print 'password match' otherwise print 'password mismatch'
'''
password = input("enter your password>>> ")
confirm_password = input("re-enter ypur password>>> ")
if password == confirm_password:
    print("password match")
else:
    print("password mis-match")
