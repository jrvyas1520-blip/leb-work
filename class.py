class person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display_details(self):
        print(f"name: {self.name}, age: {self.age}")

p1 = person("aarav",20)
p2 = person("meera",23)

p1.display_details()
p2.display_details()