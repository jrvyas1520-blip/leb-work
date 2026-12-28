class sample:
    def __init__(self, name):
        self.name = name
        print(f"object '{self.name}' created")

    def __del__(self):
        print(f"destructors called: object '{self.name}' destroyed.")

obj1 = sample("obj1")
obj2 = sample("obj2")
obj3 = sample("obj3")

del obj1
print("after deleting obj1")

del obj2, obj3
print("end of program")