# 创建类
class Student(object):
    name = "hayaku"
    gender = "male"

# 创建对象，给对象赋值
kakuya = Student()
print(kakuya.name)
kakuya.name = "kayaku"
print(kakuya.name)

# 创建对象，向上查找类的默认值
miyou = Student()
print(miyou.name)
Student.name = "miyou"
print(miyou.name)
