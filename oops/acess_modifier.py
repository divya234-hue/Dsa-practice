# public acees modifier---- class k bahr bhi acess kr skte hai 
class student:
    def __init__(self,name,age):
        self.name =name
        self.age = age
s1 = student("divya",20)
print(s1.name,s1.age)


# protected acces modifier
class student:
    def __init__(self):
        self._marks = 89
s1 = student()
print(s1._marks)

# private acces modifier
class student:
    def __init__(self):
        self.__marks = 90
s1 = student()
print(s1.__marks)