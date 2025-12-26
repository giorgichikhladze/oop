from dataclasses import dataclass
from operator import index


@dataclass
# 1.
class BankAccount:
    def __init__(self, __balance, __owner):
        self.__balance = __balance
        self.__owner = __owner

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        self.__balance -= amount
        if self.__balance < 0:
            raise Exception("Balance cannot be negative")

    def get_balance(self):
        return self.__balance

    def get_owner(self):
        return self.__owner

acc = BankAccount(100, 'Giorgi')
print(f"{acc.get_owner()}-ს ანგარიშზე არის {acc.get_balance()}$")

acc.deposit(500)
acc.withdraw(250)

print(f"{acc.get_owner()}-ს ანგარიშზე არის {acc.get_balance()}$")

# 2.

class ShoppingCart:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __eq__(self, other):
        return len(self) == len(other) and self.items == other.items

c1 = ShoppingCart(['წიგნი', 'ვაშლი', 'კალამი'])
c2 = ShoppingCart(['პომიდორი', 'კარტოფილი', 'კომბოსტო'])
c3 = ShoppingCart(['წიგნი', 'ვაშლი', 'კალამი'])
c4 = ShoppingCart(['მაისური', 'ქუდი', 'შარვალი'])

print(c1 == c2)
print(c1 == c3)
print(c1 == c4)

# 3.

class Book:
    title: str
    author: str
    year: int

    def is_classic(self):
        if self.year < 1970:
            return True

x = Book(title="A song of ice and fire", author="George R.R Martin", year=1991)
y = Book(title="The Great Gatsby", author="Scott F. Fitzgerald", year=1925)
z = Book(title="Faust", author="Goethe", year=1790)

list = [x,y,z]

for i in list:
    if i.is_classic():
        print(f"{i.title} კლასიკაა")
    else:
        print(f"{i.title} თანამედროვეა")

# 4.

class Person:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print(f'Person {self.name} deleted')

x = Person('Giorgi')
del x

# 5.

class CustomList:
    def __init__(self, items):
        self.elements = items

    def __getitem__(self, index):
        return self.elements[index]

    def __setitem__(self, key, value):
        self.elements[key] = value

    def __iter__(self):
        return iter(self.elements)

list = CustomList(['მაისური', 'შარვალი', 'ქუდი', 'ქურთუკი'])

#ინდექსი
print(f"სიის პირველი ინდექსი არის {list[1]}")

#შეცვლა
list[1] = "წიგნი"
print(f"სია შეიცვალა {list.elements}")

#For loop
for item in list:
    print(item)

# 6.

class Refrigerator:
    def __init__(self, items):
        self.items = items

    def __contains__(self, item):
        return item in self.items

    def __str__(self):
        for w in self.items:
            if w.startswith('N'):
                return "True"
            else:
                return "False"

    def __del__(self):
        print("Fridge unplugged")

x = Refrigerator(['Milk', 'Apple', 'Yogurt', 'Butter'])

if x.__contains__('Milk'):
    print("Milk is in the fridge")
print(x)

# 7.

class FunnyCalculator:
    def __init__(self):
        pass

    def __add__(self, other):
        return "Why are you adding numbers? Just buy a calculator"

    def __mul__(self, other):
        return "Multiplication is too mainstream..."

    def __truediv__(self, zero):
        return "ZeroDivisionError? Nah, let’s just say infinity"

    def __str__(self):
        return "I’m the funniest calculator in Python!"

calc = FunnyCalculator()

print(calc + 5)
print(calc * 2)
print(calc / 10) # 10 / Calc არ მუშაობდა, როგორც ვნახე rtruediv მჭირდება ამისთვის.



