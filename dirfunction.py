class calculator:
    brand = "armani"
    def add(self, a, b):
        return a + b
calc = calculator()
attributes_and_method = dir(calc)
print(attributes_and_method)
