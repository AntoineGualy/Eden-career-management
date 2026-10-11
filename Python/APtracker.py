from applications import (
    submitted_application_list,
    main_menu,
    add_application, 
    view_applications, 
    update_application, 
    search_applications, 
    delete_application,
    )


from statistics import (view_statistics)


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
            view_statistics(submitted_application_list)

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