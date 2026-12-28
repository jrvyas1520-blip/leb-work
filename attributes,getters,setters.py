class book:
    def __init__(self, title="", author=""):
        self.__title = title
        self.__author = author

    def set__title(self,title):
        if not isinstance(title, str):
            self.__title = title
        
    def get_title(self):
        return self.__title

    def set_author(self, author):
        self.__author = author

def get_author(self):
        return self.__author
b= book()
b.set_title("clean code")
b.set__title("clean code")
b,set_author("robert c martin")

print("Title: ", b.get_title())
print("Author: ", b.get_author())