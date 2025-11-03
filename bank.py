class BankAccount:
    def __init__(self,account_number, balance):
        self.account_number = account_number
        self.balance = balance
        
        
    def depositdeposit(self,amount):
        self.balance += amount
        
        
    def withdraw(self,amount):
        if self.balance - amount > 0 :
            self.balance -= amount
        else: print(f"con't reduce {amount} from {self.balance}" )
        
    def get_balance(self):
        return f"your balance is {self.balance}"
        
# bank_account = BankAccount(1234,0)
# bank_account.depositdeposit(20)
# bank_account.withdraw(19)
# bank_account.withdraw(22)
# print(bank_account.get_balance())




class Rectangle:
    def __init__(self,width, height):
        self.width = width
        self.height = height
        
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2*(self.width + self.height)
    
# rectangle1 = Rectangle(2,3)
# print('area: ',rectangle1.area())
# print('perimeter: ',rectangle1.perimeter())






class Student:
    def __init__(self,name, grades = []):
        self.name = name
        self.grades = grades

    def add_grade(self, grade):
        self.grades.append(grade)
    
    def average(self):  
        avg = sum(self.grades) / len(self.grades)
        return avg

# student1 = Student('asaf')
# print('grade: ',student1.add_grade(100))
# print('grade: ',student1.add_grade(0))
# print('average: ',student1.average())




class Book:
    def __init__(self,title, author, pages, is_read = False):
        self.title = title
        self.author = author
        self.pages = pages
        self.is_read = is_read
    
    def info(self):
        print(f"title: {self.title}   author: {self.author}    pages: {self.pages}    is_read: {self.is_read}" )

    def mark_is_read(self):
        self.is_read = True
        
# h = Book('MOMO','moshe',5)
# h.mark_is_read()
# h.info()






class Counter:
    def __init__ (self):
         self.count = 0
 
    def increase(self):
        self.count += 1


    def decrease(self):
        self.count -= 1
        
    def reset(self,):
        self.count = 0
        
    def get_value(self):
        print( self.count)





class ShoppingItem:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
 
    def total_price(self):
        return self.price * self.quantity

x = ShoppingItem('bla',1,3)




class Timer:
    def __init__(self, seconds):
        self.seconds = seconds
    def set_time(self, seco):
        self.seconds = seto


    def get_time():
        min =  self.seconds // 60
        sec = self.seconds % 60
        return seconds formatted as mm:ss (string)






class Person(self,name,age):
    def birthday(self):
        self.age += 1

    def introduce(self): 
        return f'Hi, my name is {self.name} and I am {self.age} years old.'









class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
       
    def r(self):
        return self.x, self.y
        
         
    @staticmethod
    def distance(p1, p2):
        dx = p1.x - p2.x
        dy = p1.y - p2.y
        return (dx**2 + dy**2) ** 0.5


# p1 = Point(10, 20)
# p2 = Point(13, 24)
# d = Point.distance(p1, p2) # Static method




class Line:
    
    count = 0
    def __init__(self , a ,b):
        self.a = a
        self.b = b
        Line.count += 1
        
    def show(self):
        print('a: ',self.a,'b: ', self.b)
        
    def length(self):
        d = (self.a[0] - self.b[0]) + (self.a[1] - self.b[1])
        print( self.b )
        
    @staticmethod
    def is_horizontal(self):
        if self.a[1] == self.b[1]:
            return True
        else: return False
    @staticmethod
    def is_vertical(self):
        if self.a[0] == self.b[0]:
            return True
        else: return False
        
        
    @classmethod
    def how_many(cls):
        print(cls.count)
     
p1 = Point(10, 20)
p2 = Point(13, 20)
l1 = Line(p1.r(),p2.r())

# print(l1.is_horizontal(l1))