class animal:
    def __init__(self,name):
        self.name = name
    def display_name(self):
        print(f"animal name:{self.name}")

a1 = animal("lion")
a2 = animal("elephant")
a1.display_name()
a2.display_name()