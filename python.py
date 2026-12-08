def change():
    pass

def view():
    if master_pwd == "Adrin123":
        with open("new.txt" , "r") as f:
            for line in f.readlines():
                print (line)
def change():
    if master_pwd == "Adrin123":
        with open("new.txt" , "w") as f:
            f.write(y)
        print("Password  HAS BEEEEEEEEN saved")
        
    

while True:
    master_pwd = input("Enter your master pasword to make changes and get into the data base: ")
    x = input("What do you want to do (View or change password?)")
    if x == "View":
        view()
    elif x == "change":
        y = input("Enter a new password: ")
        change()

    