








# COMFIRMATION THAT COMFIRMS USER WANT TO GO FORWARD
def confirmation():
    user_input = input("Are you sure you want to continue (yes/no): ").lower()
    if user_input == "yes":
        return True
    else:
        return False

