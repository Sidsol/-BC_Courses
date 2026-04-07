class Die:
    def __init__(self, sides=6):
        self.__value = 1
        self.__sides = sides

    def getValue(self):
        return self.__value

    def roll(self):
        self.__value = random.randrange(1, self.__sides + 1)


class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
        
class PrintedBook(Book):
    def __init__(self, title, author, price, pages):
        super().__init__(title, author, price)
        self.pages = pages
        
class EBook(Book):
    def __init__(self, title, author, price, file_size):
        super().__init__(title, author, price)
        self.file_size = file_size
        
class AudioBook(Book):
    def __init__(self, title, author, price, duration):
        super().__init__(title, author, price)
        self.duration = duration
        


class Author:
    def __init__(self, name, nationality):
        self.name = name

class Publisher:
    def __init__(self, name, country):
        self.name = name
        self.country = country

class Book:
    def __init__(self, title, price, author, publisher):
        self.title = title
        self.price = price
        # Composition: Book has an Author
        self.author = author
        # Composition: Book has an Publisher  
        self.publisher = publisher 