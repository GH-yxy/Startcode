# 类方法、静态方法
class Person:
    __age = 17
    __height = 165

    @classmethod
    def age_update(cls):
        cls.__age = cls.__age + 1

    @classmethod
    def show_age(cls):
        print(f'Age: {cls.__age}')

    @staticmethod
    def height_update():
        Person.__height = Person.__height + 5

    @staticmethod
    def show_height():
        print(f'Height: {Person.__height}')


Person.show_age()
print("--------------------")
Person.age_update()
Person.show_age()

print("--------------------")
Person.show_height()
print("---------------------")
Person.height_update()
Person.show_height()