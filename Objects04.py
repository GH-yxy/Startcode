# 魔术方法
class Student:
    name = ''
    age = 0

    def __init__(self, name, age = 17):
        self.name = name
        self.age = age

    def show(self):
        print(self.name)
        print(self.age)

kakuya = Student('kakuya')
kakuya.show()