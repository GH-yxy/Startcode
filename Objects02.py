# 创建对象
class Student:
    name = 'hayaku'
    recipe = ['fish','rice','chicken']

    def dance(self):
        print(f"{self.name} is dancing.")

    def print_hi(self):
        print(f"Hi,I am {self.name}.")

    def make_dinner(self):
        for dinner in self.recipe:
            print(f"{self.name} is making dinner: {dinner}")

hayaku = Student()
hayaku.dance()
hayaku.print_hi()
hayaku.make_dinner()

print("----------------------------------")

hayaku.recipe.append('chicken')
hayaku.make_dinner()
print("----------------------------------")

kakuya = Student()
kakuya.name = "kakuya"
kakuya.recipe = hayaku.recipe.copy()
hayaku.recipe.copy()

# print(kakuya.recipe)
kakuya.dance()
kakuya.recipe.append('fired rice')
# print(kakuya.recipe)
kakuya.make_dinner()
