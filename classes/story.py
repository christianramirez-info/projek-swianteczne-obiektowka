class Story:
    def __init__(self):
        pass

    def choice(self, pathamount, path1, path2):
        c = input("twoje decysie: ")

        if c == "1":
            return path1
        elif c == "2":
            return path2
        else:
            return "404 NOT FOUND"