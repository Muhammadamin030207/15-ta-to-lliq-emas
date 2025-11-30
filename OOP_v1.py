# 1
class Car:
    def __init__(self, model, year):
        self.model = model
        self.year = year

    def __str__(self):
        return f"Model: {self.model}, Year: {self.year}"
    
car1=Car("BMW", 2010)
print(car1)
print("_" * 30)

# 2
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Salom mening ismim {self.name} mening yoshim: {self.age} "
    
student1=Student("Muhammadamin", 15)
print(student1)
print("_" * 30)

# 3
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

rectangle=Rectangle(200,10)
print(rectangle.area())
print("_" * 30)

# 4
class Phone:
    def __init__(self, model, memory):
        self.model = model
        self.memory = memory

    def __str__(self):
        return f"Bu telefonning modeli {self.model} , va telefonning xotirasi {self.memory}"
    
print("Telefon yaratildi")
phone=Phone("IPhone","256GB")
print(phone)
print("_" * 30)

# 5
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def __str__(self):
        return f"Assalomu alaykum bu sizning hisobdagi summangiz: {self.balance}"
    
print("Hisob ochildi")

account=BankAccount("100000$")
print(account)
print("_" * 30)

# 6
class Store:
    tax = 12  

    def __init__(self, name, products):
        self.name = name
        self.products = products
        print("Do'kon yaratildi")   

    def __str__(self):
        return f"Do'kon: {self.name}  Mahsulotlar soni: {self.products}  Soliq: {Store.tax}%"
    
store=Store("Bot Market", 300)
print(store)
print("_" * 30)

# 7
class School:
    country = "Uzbekistan"

    def __init__(self, name, students):
        self.name = name
        self.students = students
    
     
    def __str__(self):
        return f"Maktab: {self.name} O'quvchilar soni: {self.students} Davlati {self.country}"
    
school = School("TATU",1000)
print(school)
print("_" * 30)

# 8
class Worker:
    company = "Apple"
    def __init__(self, name, position):
        self.name = name
        self.position = position

    def __str__(self):
        return f"Ismim {self.name} soham lavozimim {self.position}"


worker = Worker("Muhammadamin", "Middle Fullstack Dasturchi")
print(worker)
print("_" * 30)
# 9
class Car:
    count = 0

    def __init__(self, model):
        self.model = model
        Car.count += 1
    def __str__(self):
        return f"Mashinaning nomi bu {self.model}  uning nomeri {self.count}" 

car1 = Car("BMW")
car2 = Car("Malibu")

print(car1)
print(car2)
print("_" * 30)

# 10
class University:
    max_students = 1000

    def __init__(self, name, direction):
        self.name = name
        self.direction = direction
    def __str__(self):
        return f"Talabaning ismi {self.name}Yo'nalishi bo'yicha {self.direction} uning limiti: {self.max_students}"

university = University("Jasur", "IT")
print(university)
print("_" * 30)

# 11
class Mathop:
    def __init__(self,a,b=1):
        self.a=a
        self.b=b

    def multiply(self):
        return self.a *self.b
    

math = Mathop(12)
print("Natija:", math.multiply())
print("_" * 30)

# 12
class Employee:
    def __init__(self,maosh):
        self.maosh=maosh

    def update_salary(self,present=10):
        self.maosh += self.maosh * present / 100

user=Employee(123)
user.update_salary()
print("Maosh:", user.maosh)
print("_" * 30)

# 13
class User:
    def __init__(self,sabab="unknown"):
        self.sabab=sabab


    def __str__(self):
        return f"User ban qilindi. Sabab: {self.sabab} tomonidan "
    
usr=User()
print(usr,"Qoida buzildi!")
print("_" * 30)

# 14
class Temperature:
    def __init__(self, temp):
        self.temp = temp

    def increase(self, value=1):
        self.temp += value


temp = Temperature(20)
temp.increase(18)
print("Harorat:", temp.temp)
print("_" * 30)
# 15
class Calculator:
    def __init__(self,a=0,b=0):
        self.a=a
        self.b=b
    def add(self, ):
        return self.a + self.b

  

calculator = Calculator(7,3)
print("Yig'indi:", calculator.add())
