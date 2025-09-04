from shared_data import ContactStorage

class ViewContact:
    @classmethod
    def viewcontact(cls):
        contacts = ContactStorage.get_all_contacts()
        if not contacts:
            print("No contacts available.")
        else:
            print("\Contact List:")
            for name, details in contacts.items():
                print(f"Name   : {name}")
                print(f"Phone  : {details.get('phone_no')}")
                print(f"Email  : {details.get('email_Id')}")


