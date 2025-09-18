from getpass4 import getpass
#import the getpass library that allows to blur password as it is typed 

bank_file = open("banking_users 2.txt").read()
# print(bank_file)
#open and read file with info name, password, balance 

user_name = []
password = []
balance = []
#create empty lists to be filled later 

split_file = bank_file.strip().split("\n")
#split txt file rows into list by new line 

for entry in split_file: 
    file_lst = entry.split(",")
    #split the rows of file again by comma to create small lists in format: 'name','password','balance'
    # print(file_lst)

    user_name.append(file_lst[0])
    password.append(file_lst[1])
    balance.append(file_lst[2])
    #append the names, passwords, balances into separate lists (arrays)

while True: 

    #ask user what they would like to do
    menu = input("\nPlease select one of the options below:\nPRESS 1: Log in\nPRESS 2: Register Account\nPRESS 3: Quit\n:").strip()
    #menu
    
    if menu == "1": 
        user_name_inpt = input("Username: ")
        password_inpt = getpass("Password: ")
        #create if function if they press 1 and then give them option to log in 

        login_details_correct = False 
        user_index = None
        #assume login details are not correct and there is no user_index : see use later 
        #user_index is important, because we use it later to determine other things. we need it to have weight outside for loop, 
        # thus here we define it as = None, so that later we can define it as x 

        for x in range(len(user_name)): 
            if user_name_inpt == user_name[x] and password_inpt == password[x]:
                #if what the user writes is equal to the username and password that corresponds to it, print the balance 
                txt = f"Balance: {balance[x]}" 
                print(txt)
                login_details_correct = True 
                #we can't prove if details are false, only if they are True, which is why we assume they are false, 
                # but here since user input = user name/password (corresponding), they are true!
                user_index = x
                break
        
        if login_details_correct == True: 
        #this only happens if details are True. If not, it skips to the step bellow where it says they are not correct. 

            menu2 = input("\nPlease select one of the options below:\nPRESS 1: Go back to menu\nPRESS 2: Add or Withdraw Balance\n:").strip()
            if menu2 == "1": 
                continue 
                #continue here takes us back to the while true loop
        
            if menu2 == "2": 
                print(txt)
                menu3 = input("\nPRESS 1: Add\nPRESS 2: Withdraw\nEnter here:").strip()
                if menu3 == "1": 
                    add_b = input('Enter amount you wish to add:\n')
                    
                    new_b = int(balance[user_index]) + int(add_b)
                    balance[user_index] = str(new_b)
                    print(new_b)
                    #the new balance is the balance that was there before (which is why x was important!) plus user input
                    #but important to turn both into integers as before they are strings and you can't add strings!

                if menu3 == "2": 
                    with_b = input("\nEnter amount you wish to withdraw: ")

                    new_b = int(balance[user_index]) - int(with_b)
                    if new_b >= 0:
                        #same here but balance need to be more than 0, otherwise else: it doesn't work (aka: ur too broke)
                        balance[user_index] = str(new_b)
                        print(new_b)
                    else: 
                        print("ur broke as hell, try again")
        
        
        else:
            print("\nIncorrect Login Details.\n")

    elif menu == "2":

        # ask user for name and password to register with
        registr_name = input("Please enter name:\n")
        registr_password = input("Please enter password:\n")

        # loop through all passwords in password list
        for existing_password in password: 
            if registr_password == existing_password: # if password matches with existing, tell user and exit loop
                print("\nThis password is taken, please try again")
                break 

        else: # this else statement is part of a for-else statement, this will only run if the for loop is not broken with the break keyword
            # the above for loop will be broken with "break" if the entered password already exists, thus the below code which 
            # appends data to the .txt only occurs if the entered password does not match and existing password
            with open("banking_users 2.txt", "a") as f: 
                f.write(f'\n{registr_name},{registr_password},100')
                user_name.append(registr_name)
                password.append(registr_password)
                balance.append("100")
        #so this whole sequence is odd bc for + else is not typical 
             
        
    elif menu == "3":
        # if user selects 3 (quit program) the while True loop is broken and the rest of the code is ran which saves to the file
        break 

# read the text file 
# made 3 empty lists
# split file by \n
#split by ',' 
# appended to the 3 lists 
# reverse this list 

# creating empty list to store rows of data in
all_string_list = []

# looping through the indexes of the 3 user data lists made
for y in range(len(user_name)): 
    # joining the name, password and balance of each user together by "," using the index, format: "user,password,bal"
    # and then appending it to the list to store rows of data
    it_string = f'{user_name[y]},{password[y]},{balance[y]}'
    all_string_list.append(it_string)
    
# list that now holds all rows of data with the user data values separated by "," , is now joined together with the 
#  new line character to create one continuous string.
joined_list = "\n".join(all_string_list)

# the string is then used to (over)write to the file, to update.
with open("banking_users 2.txt","w") as upd_file: 
        upd_file.write(joined_list)

# this is all done at the end as all updates to user data (balance changes, registration) are updated to the program's lists
# and then once the program runtime is done the lists are converted to permanent .txt data


