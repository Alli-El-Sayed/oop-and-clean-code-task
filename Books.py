class Book:
    def __init__(self, id , title , author , category , availability_statue ):
        self.id = id
        self.title = title
        self.author = author
        self.category = category
        self.availability_statue = availability_statue

    def convert_book_object_to_dict(self):
        return {
            "id":self.id,
            "title":self.title,
            "author":self.author,
            "category":self.category,
            "availability_statue":self.availability_statue,
        }