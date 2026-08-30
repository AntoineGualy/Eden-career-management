
List_of_submitted_applications = []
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
        
def add_application():
    submitted_applications = {"Company" : None,
                          "Position" : None,
                          "Date" : None,
                          "Status" : None}
    
    print("=== Complete this form ===\n"
          "##########################")
    Company_name = input("Company: ")
    Position = input("Position: ")
    Appilcation_date = input("Date: ")
    Appilcation_status = input("Status: ")

    submitted_applications.update(Company = Company_name)
    submitted_applications.update(Position = Position)
    submitted_applications.update(Date = Appilcation_date)
    submitted_applications.update(Status = Appilcation_status)

    # Adds each appilcation to a list
    List_of_submitted_applications.append(submitted_applications)
    
def view_applications():
    print("=== View all applications ===\n"
          "#############################\n")
    for item in List_of_submitted_applications:
        print(f"Company: {item['Company']}\n"
              f"Position: {item['Position']}\n"
              f"Date: {item['Date']}\n"
              f"Status: {item['Status']}\n")
        
    input("\nPress Enter >>")


def update_application_status():
    print("=== Update application status ===\n"
          "#################################")
def search_applications():
    print("=== Search for applications ===\n"
          "###############################")
def delete_application():
    print("=== Delete an application ===\n"
          "#############################")
def view_statistics():
    print("=== View application statistics ===\n"
          "#############################")





def main():
    
    while True:
        user_input = main_menu()

        if user_input == "1":
            add_application()

        elif user_input == "2":
            view_applications()

        elif user_input == "3":
            update_application_status()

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
