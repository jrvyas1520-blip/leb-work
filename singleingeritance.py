class parent:
    def display(self):
        print("display method from parent class.")
class child(parent):
    pass
c = child()
c.display()