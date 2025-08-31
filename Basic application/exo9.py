class StringClass:
    def __init__(self):
        self.s = ""

    def get_String(self):
        self.s = input("Enter a string: ")

    def print_String(self):
        print(self.s.upper())

obj = StringClass()

obj.s = "hello world"
obj.print_String()  
