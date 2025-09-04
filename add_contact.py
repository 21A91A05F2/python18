from shared_data import ContactStorage

class AddContact:

    @staticmethod
    def addcontact():

        name = input("Enter your Name: ")
        phone_no = input("Enter your Phone Number: ")
        email_Id = input("Enter your Email_ID: ")
        
        result = ContactStorage.add_contact(name, phone_no, email_Id)
        print(result)

        
