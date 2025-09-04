# Storing of data in the dictonary formate: using class +classmethod:

class ContactStorage:
    _contacts = {}

       


    @classmethod
    def add_contact(cls, name, phone_no, email_Id):
        if name in cls._contacts:
            return f"contact '{name}' already exists."
        cls._contacts[name] = {"phone_no: " : phone_no, "email_Id: ": email_Id}
        return f"Contact '{name}' added Successfully."

    @classmethod
    def update_contact(cls, name, phone_no, email_Id):
        if name not in cls._contacts:
            return "Contact '{name}' not found."
        if phone_no:
            cls._contacts[name]["phone_no"] = phone_no
        if email_Id:
            cls._contacts[name]["email_Id"] = email_Id
        return f"Contact '{name}' Updated Successfully."
    

    @classmethod
    def delete_contact(cls, name):
        if name in cls._contacts:
            del cls._contacts[name]
            return f"Contact '{name}' Deleted Successfully."
        return f"Contact '{name}' not found."
    
    @classmethod
    def get_all_contacts(cls):
        return dict(cls._contacts)



