
submitted_application_list = []

# MAIN MENU FUNCTION
def main_menu():
    return input("\n"
    "##########################\n"
    "=== Internship Tracker ===\n" 
    "##########################\n"
    "\n"
    "1. Add application\n"
    "__________________\n"
    "\n"
    "2. View applications\n"
    "____________________\n"
    "\n"
    "3. Update application status\n"
    "____________________________\n"
    "\n"
    "4. Search application\n"
    "_____________________\n"
    "\n"
    "5. Delete application\n"
    "_____________________\n"
    "\n"
    "6. View statistics\n"
    "__________________\n"
    "\n"
    "7. Quit\n"
    "_______\n"
    "\n"
    "Choose an option (1, 2, 3, 4, 5, 6, 7): ")





# HOW TO ADD AN APPLICATION
def add_application():
    submitted_applications = {"Company" : None,
                          "Position" : None,
                          "Date" : None,
                          "Status" : None}
    
    print("=== Complete this form ===\n"
          "##########################")
    company_name = input("Company: ")
    position = input("Position: ")
    application_date = input("Date: ")
    application_status = input("Status: ")

    submitted_applications.update(Company = company_name)
    submitted_applications.update(Position = position)
    submitted_applications.update(Date = application_date)
    submitted_applications.update(Status = application_status)

    # Adds each appilcation to a list
    submitted_application_list.append(submitted_applications)





# HOW TO VIEW APPLICATIONS
def view_applications():
    print("=== View all applications ===\n"
          "#############################\n")
    for item in submitted_application_list:
          print(f"Company: {item['Company']}\n"
                f"Position: {item['Position']}\n"
                f"Date: {item['Date']}\n"
                f"Status: {item['Status']}\n")
        
    input("\nPress Enter >>")





#HOW TO UPDATE APPLICATIONS
def update_application():
    print("=== Update application status ===\n"
          "#################################")
    enumerated_app()
        

    list_index = int(input("Which company application would you like to change: "))
    category = input("(1 = Company), (2 = Position), (3 = Date), (4 = Status): ")

    valid_category = True
    while  booloon:
        if valid_category == "1":
            valid_category = "Company"
            booloon = False

        elif valid_category == "2":
            valid_category = "Position"
            booloon = False

        elif valid_category == "3":
            valid_category = "Date"
            booloon = False

        elif valid_category == "4":
            valid_category = "Status"
            booloon = False
        else:
            valid_category = input("INVALID INPUT! Choose 1, 2, 3, or 4: ")
            

    update = input(" Update to: ")

    submitted_application_list[list_index][category] = update
    input("\nPress Enter >>")





#SEARCH FOR SPEICIFIC APPILCATIONS
def search_applications():
    print("=== Search for applications ===\n"
          "###############################")
    enumerated_app()

    selected_app = int(input("Which Application would you like to see (1, 2, 3, 4 ...): \n"))

    item = submitted_application_list[selected_app]
    print(f"Company: {item['Company']}\n"
          f"Position: {item['Position']}\n"
          f"Date: {item['Date']}\n"
          f"Status: {item['Status']}\n")
    
    input("Press enter >>")





#DELETE APPLICATIONS
def delete_application():
    print("=== Delete an application ===\n"
          "#############################\n")
    
    enumerated_app()

    list_index = int(input("Which application would you like to delete: "))

    item = submitted_application_list[list_index]
    print(f"Company: {item['Company']}\n"
          f"Position: {item['Position']}\n"
          f"Date: {item['Date']}\n"
          f"Status: {item['Status']}\n")


    if comfirmation():
        submitted_application_list.pop(list_index)
        print("Application Deleted")
    else:
        print("Deletion cancelled")
    
    input("\nPress enter >>")
    


# VIEW STATISTICS 
def view_statistics():
    print("=== View application statistics ===\n"
          "#############################")
    
    # BECASUE YOU CAN NOT DIVIDE BY 0 
    if len(submitted_application_list) == 0:
        interview_rate =  0
    else:
        interview_rate = (interview/len(submitted_application_list))* 100
        
    
    interview = 0
    rejection = 0
    offer = 0
    withdraw = 0

    # GOES TROUGH EACH APPLICATION STATUS
    for ap in  submitted_application_list:
        status = ap["Status"].lower()

        if status == "interview":
            interview += 1

        elif status == "rejected":
            rejection += 1

        elif status == "offer":
            offer += 1

        elif status == "withdrew":
            withdraw += 1
            


    print(f"Total Applications:{len(submitted_application_list)} \n"
          f"\n"
          f"Interview: {interview}\n"
          f"Rejected: {rejection}\n"
          f"Offer: {offer}\n"
          f"Withdrawn: {withdraw}\n"
          f"Interview rate: {interview_rate}%")
    input("\nPress enter >>")
    


#  ENUMERATES FUNCTION
def enumerated_app():
    for i, item in enumerate(submitted_application_list):
        print(f"{i}: {item['Company']}\n")




# COMFIRMATION THAT COMFIRMS USER WANT TO GO FORWARD
def comfirmation():
    user_input = input("Are you sure you want to continue (yes/no): ").lower()
    if user_input == "yes":
        return True
    else:
        return False





def main():
    
    while True:
        user_input = main_menu()

        if user_input == "1":
            add_application()

        elif user_input == "2":
            view_applications()

        elif user_input == "3":
            update_application()

        elif user_input == "4":
            search_applications()

        elif user_input == "5":
            delete_application()

        elif user_input == "6":
            view_statistics()

        elif user_input == "7":
            break

        else:
            print("\n"
                "invalid option. Please choose 1, 2, 3, 4, 5, 6 or 7.\n"
                "____________________________________________________")
            input("\nPress Enter to return to main menu: ")


# for key, value in submitted_appilcations.items():
#     print(f"{key}: {value}")
# input("\nPress Enter >>")


    


if __name__ == "__main__":
    main()