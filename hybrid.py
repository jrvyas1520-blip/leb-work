class base:
    def show(self):
        print("base.show()")
class left(base):
    def show(self):
        print("left.show()")
        super().show()
class right(base):
    def show(self):
        print("right.show()")
        super().show()
class hybird(left, right):
    def show(self):
        print("hybird.show()")
        super().show()
h = hybird()
h.show()
print("mro:",[cls.__name__ for cls in hybird.__mro__])     