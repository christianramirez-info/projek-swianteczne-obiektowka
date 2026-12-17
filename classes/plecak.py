class Plecak:
    def __init__(self, space=20):
        self.space = space
        self.items = []

    def weightcheck(self):
        suma = 0 
        for item in self.items:
            suma += item.weight
        return suma

    def add_item(self, item):
        if item.weight > self.space - self.weightcheck():
            return False
        else:
            self.items.append(item)
            return True

    def remove_item(self, item):
        if item in self.items:
            self.items.pop(self.items.index(item))
            return True
        else:
            return False

    def listcontents(self):
        for item in self.items:
            print(item)
