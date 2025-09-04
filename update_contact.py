from shared_data import ContactStorage

class UpdateContact:
    @staticmethod
    def updatecontact():
        name = input("Enter the name of the contact to update: ")
        phone_no = input("Enter new phone number : ")
        email_Id = input("Enter new email : ")

        phone_no = phone_no if phone_no.strip() else None
        email_Id = email_Id if email_Id.strip() else None

        result = ContactStorage.update_contact(name, phone_no, email_Id)
        print(result)
