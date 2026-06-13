class Human:
    def __init__ (self, id , name , email ):
        self._id = id
        self._name = name
        self._email = email
    def convert_Member_object_to_dict(self):
        return {
            "id":self._id,
            "name":self._name,
            "email":self._email,   
        }
    


class Member(Human):
    def __init__(self, id , name , email ,  borrowed_books: list ,membership_type):
        super().__init__(id , name , email)
        self._membership_type = membership_type
        self._borrowed_books = borrowed_books
    def convert_Member_object_to_dict(self):
        data = super().convert_Member_object_to_dict()
        data.update({
            "membership_type":self._membership_type,
            "borrowed_books":self._borrowed_books
        })
        return data
    def borrow_book(self, book_Name):
        self._borrowed_books.append(book_Name)
    
     
    
    
    
class Moderator(Human):
    def __init__(self, id , name , email ,  salary):
        super().__init__(id , name , email)
        self._salary = salary
        
    def convert_Member_object_to_dict(self):
        data = super().convert_Member_object_to_dict()
        data.update({
            "salary":self._salary
        })
        return data
    
           