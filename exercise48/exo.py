class myString(str):
    
    def __init__(self, name):
        self.name = name
    
    def appendMethod(self,element):
        return self + element
    
    def popMethod(self):
       new_list =  self.split(" ")
       new_list.pop(1)
       return(new_list)
    
test_01 = myString("je m'appelee ")

# print(test_01.appendMethod("lovelie"))
print(test_01.popMethod())