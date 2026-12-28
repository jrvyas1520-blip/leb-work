class rectangle:
    def __init__(self, length,width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    
rect = rectangle(12,5)
print(f"length:{rect.length}, width:{rect.width}")
print(f"area:{rect.area()}")