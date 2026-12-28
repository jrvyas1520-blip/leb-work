class employee:
    def __init__(self, name="not assigned", role="staff"):
        self.name = name
        self.role = role
        print(f"employee created: {self.name}({self.role})")

    def __del__(self):
        print(f"goodbye, {self.name}! record removed.")

emp = employee()
del emp