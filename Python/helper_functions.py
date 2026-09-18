




#  ENUMERATES FUNCTION
def enumerated_app(application_list):
    for i, item in enumerate(application_list):
        print(f"{i}: {item['Company']}\n")




# COMFIRMATION THAT COMFIRMS USER WANT TO GO FORWARD
def comfirmation():
    user_input = input("Are you sure you want to continue (yes/no): ").lower()
    if user_input == "yes":
        return True
    else:
        return False

