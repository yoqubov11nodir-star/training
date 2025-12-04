# 1 - misol============================================================
# parametrli konstruktor
class A:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# parametrsiz konstruktor
class B:
    def __init__(self):
        print("Parametr yo'q")

# default konstruktor
class C:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

# 2 - misol ============================================================
# instance method
class R:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"Name: {self.name}, Age: {self.age}"

s1 = R("Ali", 10)
# print(s1.info())

# class method
class K:
    school = "Uzbekistan school"

    @classmethod
    def get_school(cls):
        return f"School: {cls.school}"

# print(K.get_school())

# static method
class Student:
    @staticmethod
    def is_adult(age):
        return age >= 18

# print(Student.is_adult(20))

# 3 - misol ============================================================
class Animal:
    def sount(self):
        print("Hayvon")

class Dog(Animal):
    def sount(self):
        print("Vov vov")

class Cat(Animal):
    def sount(self):
        print("Miyov miyov")

s2 = [Dog(), Cat()]
# for s in s2:
    # s.sount()
