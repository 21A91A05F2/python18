from shared_data import ContactStorage

class DeleteContact:
    @classmethod
    def deletecontact(cls):
        name = input("Enter the name to delete: ").strip()
        result = ContactStorage.delete_contact(name)
        print(result)

        
