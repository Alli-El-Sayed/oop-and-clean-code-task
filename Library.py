import json 
from Books import Book
from Members import Member
from Members import Moderator



with open("Books.json","r") as Books_file:
    Books = json.load(Books_file)

with open("Members.json","r") as Members_file:
    Members = json.load(Members_file)


class Library:
    def __init__(self, name , address , books: list , members: list):
        self.name = name
        self.address = address
        self.books = books
        self.members = members
        self.Books_list = []
        self.Members_list = []
    
    def add_book_to_json_file(self,book):
        self.Books_list.append(book.convert_book_object_to_dict())
        with open("Books.json","w") as Books_file:
            json.dump(self.Books_list,Books_file,indent = 4)

    def remove_book_from_json_file(self,book_id):
        books_list = list(Books)
        for book in books_list:
            if book["id"] == book_id:
                books_list.remove(book)
            else:
                print("Book not found")
        with open("Books.json","w") as Books_file:
            json.dump(self.Books_list,Books_file,indent = 4)


    
    def add_member_to_json_file(self,member):
        self.Members_list.append(member.convert_Member_object_to_dict())
        with open("Members.json","w") as Members_file:
          json.dump(self.Members_list,Members_file,indent = 4)

    def remove_member_from_json_file(self,member_id):
        members_list = list(Members)
        for member in members_list:
            if member["id"] == member_id:
                members_list.remove(member)
            else:
                print("Member not found")
        with open("Members.json","w") as Members_file:
            json.dump(members_list,Members_file,indent = 4)

library = Library("City Library", "123 Main St", [], [])
library.remove_member_from_json_file("3")


'''first_book = Book("1","one piece","Eiichiro Oda","Manga","Available")





library = Library("City Library", "123 Main St", [], [])
library.add_book_to_json_file(first_book)

second_book = Book("1","one piece","Eiichiro Oda","Manga","Available")
library.add_book_to_json_file(second_book)

member1 = Member("1","Ali","aliElsayed@gmail.com",[],"student")
library.add_member_to_json_file(member1)'''