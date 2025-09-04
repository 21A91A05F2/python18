from add_contact import AddContact
from update_contact import UpdateContact
from view_contact import ViewContact
from delete_contact import DeleteContact
from exit_program import ExitProgram

def main():
    while True:
        
        option = input('''\n===== Contact Management Menu =====
                       1. Add Contact
                       2. Update Contact
                       3. View Contacts
                       4. Delete Contact
                       5. Exit
                       Enter your option: ''')

        if option == "1":
            AddContact.addcontact()
        elif option == "2":
            UpdateContact.updatecontact()
        elif option == "3":
            ViewContact.viewcontact()
        elif option == "4":
            DeleteContact.deletecontact()
        elif option == "5":
            ExitProgram.exitprogram()
        else:
            print(" Invalid option. Please try again.")

            
if __name__ == "__main__":
    main()

