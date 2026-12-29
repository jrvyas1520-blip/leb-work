class grandparent:
    def role(self):
        print("role: grandparent")
class parent(grandparent):
    def role(self):
        print("role: parent")
class child(parent):
    def role(self):
        print("role: child")
gp = grandparent()
p = parent()
c = child()

gp.role()
p.role()
c.role()