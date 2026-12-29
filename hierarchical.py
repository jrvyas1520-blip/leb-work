class animal:
    def breathe(self):
        print("breathing...")
class dog(animal):
    def bark(self):
        print("dog : woof!")
class cat(animal):
    def meoww(self):
        print("cat: meoww!")
d = dog()
c = cat()
d.breathe()
d.bark()
c.breathe()
c.meoww()