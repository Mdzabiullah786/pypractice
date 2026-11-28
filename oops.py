# empty class
'''class Student:
    pass # here we can pass multiple object without any limitation.
s1 = Student()# object or instances,
print(s1) # it will show what is s1 
print(type(s1)) # it will show  the object belongs to which class and which type of object is stored  not show type as object 
print(type(Student)) # it show the what is  Student
# use dir() & __dict__ to show whether the class is empty or full fill with code 
print(dir(Student)) # --> 8 & 9 both will show same output both will show only in built Attributes and nothing extra  
print(Student.__dict__) # when class is not empty the both will show attributes and content in the class.'''
'''class Student:
    pass
s1 = Student()
s1.name = "Md Zabiullah"
s1.section = "EK"
s2 = Student()
s2.name = "salim"
s2.Class = "Eng"
print(s1.name,s1.section,s2.name,s2.Class)# here you can see there we can pass multiple object in empty class'''
# full class 
'''class Student: # class is blue print or sancha in lay man language(using this we create multiple object or define it ) 
    name = "karan"# name = " " both will get updated after when ever you define object variables in object with that data mean priorty(clss > obj).
    marks= 90 # or marks = 0
s1 = Student()
s1.name = "harish"
s1.marks = 80
print(s1.name)
print(s1.marks)
s2 = Student() # student 2 
print(s2.name) # here you can see we have not defining the object for student or s2 then it is not going to be updated it will get data from class what ever we have defining for the object. 
print(s2.marks)
# or we can print like that
print(s1.name,s1.marks,s2.name,s2.marks)
print(dir(Student))
print(Student.__dict__)'''

'''class Student:
    def getdata(self,name,marks):# self is a alias it's not mandatory to use only self it's just for defining the class best practice use self only.
        self.name = name 
        self.marks = marks
    def display(self):
        print(self.name)
        print(self.marks)
s1 = Student()   # Student("karan",90)if i write like this then display method show student("karan",90) thats not we want.
s1.getdata("Karan", 90) # here you can see as i have not use the constructor now i will have to call the function getdata everytime for every students thats the drawback, that's why we use constructor.
s1.display()'''
"""or we can write (no need of display function.)
s1 = Student("Karan",90)
print(s1.name)
print(s1.marks) in place of definig function"""
#.................................................here we are going to learn about constructor..................................................
# %%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%5default constructor whether you write or not it always present$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
'''class Student:
    def __init__(self):
        pass'''
#==================================================parametarized Constructor=================================================================
'''class Student:
    def __init__(self,name,marks):
       self.name = name
       self.marks = marks 
    def display(self):
      print(self.name)
      print(self.marks)
marks= int(input())
name = input( "name:", )
s1 = Student(name,marks)
s1.display()'''
#  OR we replace display methode code to this without using function.
'''s1 = Student(name,marks)    
print(s1.name, s1.marks)'''
# Q.no 1
'''class Mobile:
    def __init__(self,Brand,Model,Price):
        self.Brand = Brand
        self.Model = Model
        self.Price = Price
Brand = "Nokia"
Model = 2012
Price = 6000
s1 = Mobile(Model,Brand,Price)
print(s1.Model,s1.Price,s1.Brand)'''
"""or we use function instead writing multiple code
    def display(self):
        print(self.Brand,self.Model,Self.Price)
s1 = Mobile(Brand,Model,Price)
s1.display()"""
#/////////\\\\\\\\\///////\\\\\\\\\\\\\////////////Q.NO2///////////////\\\\\\\\\\\\\\\\\\\/////////////////
'''import math
class Circle:
    def __init__(self,area,circumference):
        self.area = area
        self.circumference = circumference
r = int(input("radius: "))
area = math.pi*r**2
circumference = math.tau*r
s1 = Circle(area,circumference)
print(f"{s1.area:.2f},{s1.circumference:.2f}")'''


"""or we can write like this
import math
class Circle:
    def __init__(self,area,circumference):
        self.area = area
        self.circumference = circumference
        
    def display(self):
        
        print(f"{self.area:.2f}")
        print(f"{self.circumference:.2f}") 
r = int(input())    
area = math.pi*r**2
circumference=math.tau*r
s1 = Circle(area,circumference)
s1.display() """
"""or we can write like this
class Circle:
    def __init__(self,r):
        self.r=r
    def display(self):
        area = math.pi*self.r**2
        circumference = math.tau*self.r
        print(f"{area:.2f},{circumference:.2f}")
s1 = class(r)
s1.display"""
#################################################################################### q.no.3 
'''class Marks:
    def __init__(self,percentage):
        self.percentage = percentage
m1 = int(input())
m2 = int(input())
m3 = int(input())
totmarks = int(input("total marks: "))
percentage = ((m1+m2+m3)/totmarks)*100
s1 = Marks(percentage)
print(s1.percentage)'''
########################OR#########################
'''class Marks:
    def __init__(self,percentage):
        self.percentage = percentage
    def display(self):
        print(self.percentage)
m1 = int(input("m1: "))
m2 = int(input("m2: "))
m3 = int(input("m3: "))
totmarks = int(input("totmarks: "))
percentage = ((m1+m2+m3)/totmarks)*100
s1 = Marks(percentage)
s1.display()'''
#################OOOOOOOOOOOOOOOORRRRRRRRRRRRRRRRRRRRRRRRRRRRR##############################
"""class Marks:
    def __init__(self,m1,m2,m3,totm):
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        self.totm = totm
    def display(self):
        percentage = ((self.m1+self.m2+self.m3)/self.totm) * 100
        print(percentage)
m1 = int(input("m1: "))
m2 = int(input("m2: "))
m3 = int(input("m3: "))
totm = int(input("totmarks: ")) 
s1 = Marks(m1,m2,m3,totm)
s1 .display()"""
# encapsulation
# class Employee:
#     pass
# s1 = Employee()
# s1.salary = 67500
# s1.name = "Md Zabiullah"
# print(s1.name,s1.salary)
# # method2 
# class Worker:
#     def get(self,Name,Salary):
#         self.Name = Name
#         self.Salary = Salary
# f1 = Worker()
# f2  = Worker()
# f1.get("salim",1234)
# f2.get("karan",456)
# print(f1.Name,f1.Salary)
# print(f2.Name,f2.Salary)
# Polymorphism(In OOPs, polymorphism allows the same function or method name to perform different tasks or behave differently
#  depending on the object or the arguments.)=> one Name Many forms(diff methods/func)
'''class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

d = Dog()
c = Cat()

d.sound()
c.sound()
# concept of overloading(Same method name but different parameters.)
class Data:#here we are using default arguement
    def Student(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is not None:
            print("details:", a, b, c)
        elif a is not None and b is not None:
            print("details:", a, b)
        elif a is not None:
            print("details:", a)
        else:
            print("No details provided")

obj = Data()
obj.Student("Md Zabiullah", 67500, "EK")
class Area:
    def ar(self,a=None,b=None):
        if a and b:
            print("Area of rect:",a*b)
        else:
            print("Area of square:",a**2)
ob = Area()
ob.ar(3)
ob.ar(3,4)
class Data:
    def dat(self,name=None,marks=None):
        if name and marks:
            print(f"My name is {name} and i got marks{marks}")
        else:
            print(f"My name is {name}")
s1 = Data()
s1.dat("Salim",90)
s1.dat("Salim")
class Amount:
    def Calc(self,price = None,quantity=None):
        if price is not None and quantity is not None:
            print(price*quantity)
        else:
            print("price of 1 item:",price)
k1 = Amount()
k1.Calc(45,2)
k1.Calc(45)
class Interest:
    def Si(self,p=None,r=None,t=None):
        if p and r and t:
            print((p*r*t)/100)
        elif p and r:
            print((p*r*1)/100)
        else:
            print((p*1*1)/100)
i = Interest()
i.Si(1000,5,4)
i.Si(1000,5)
i.Si(1000)'''
#  inheritance derived class has some property of superclass 
# here we can clearly see we have to write multiple code and we have to define multiple object 
# without  using inheritance:
'''class Man:
    def set(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print(self.name,self.age)
class Student:
    def sett(self,id,marks):
        self.id = id
        self.marks = marks
    def get(self):
        print(self.id,self.marks)
p1 = Man()
p2 = Student()
p1.set("Ayush",18)
p2.sett(1234,78)
p1.display()
p2.get()'''
# inheritance(without constructor)
'''class Man:
    def set(self,name,age):
            self.name = name
            self.age = age
    def display(self):
            print(self.name,self.age)
class Student(Man):
    def sett(self,id,marks):
        self.id = id
        self.marks = marks
    def get(self):
        print(self.id,self.marks)
s1 = Student()
s1.set("salim",19)
s1.sett("Md zabiullah",18)
s1.display()
s1.get()'''
# simple method 
'''class Father:
    def car(self):
        print("father has a car")  
class Son(Father):
    def bike(self):
        print("son has a bike")
s1 = Son()
s1.car()
s1.bike()'''
# when we are using super to call the parrent class then there we use parrenthesis and we are not using self in parrenthesis 
# super().__init__()only and for calling funcn without constructor super().funcn()
# when we are using name of the class to call the parrent class then there we do not use parrenthesis but we are  using self in parrenthesis 
# class_name.__init__(self)only and for calling funcn without constructor class_name.funcn(self)
#  single label (using costructor)
'''class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
class Student(Person):
    def __init__(self, name, age,id,marks):
        super().__init__(name, age)
        self.id= id
        self.marks = marks
    def display(self):
        print(self.name,self.age,self.id,self.marks)
p1 = Student("Ayesha",19,123,98)
p1.display()'''
'''class Patient:
    def __init__(self,name,age):
        self.name = name
        self.age = age
class Inpatient(Patient):
    def __init__(self, name, age, days, charges):
        super().__init__(name, age)
        self.days = days
        self.charges = charges
        self.total = self.days * self.charges
    def display(self):
        print(self.name, self.age, self.total)
pt1 = Inpatient("salim",19,45,400)
pt1.display()'''

# inheritance (multy polym)
'''class Camera:
    def __init__(self, cam):
        self.cam = cam

class Battery:
    def __init__(self, cap):
        self.cap = cap

class Smartphone(Camera, Battery):
    def __init__(self, cam, cap, brand):
        Camera.__init__(self, cam)
        Battery.__init__(self, cap)
        self.brand = brand

    def dis(self):
        print(self.cam)
        print(self.cap)
        print(self.brand)

brand = input("Enter brand: ")
cam = input("Enter camera: ")
cap = input("Enter battery capacity: ")
ob = Smartphone(cam, cap, brand)
ob.dis()''' 
# inheritance (hybrid)
'''class person:
    def __init__(self,name,phone):
        self.name = name
        self.phone= phone
class Customer(person):
    def __init__(self,name,phone,Cid):
        person.__init__(self,name,phone)
        self.Cid = Cid
class Delivery(person):
    def __init__(self,name,phone,tame):
        person.__init__(self,name,phone)
        self.tame = tame
class Order(Customer,Delivery):
    def __init__(self,name,phone,Cid,tame,amount):
        Customer.__init__(self,name,phone,Cid)
        Delivery.__init__(self,name,phone,tame)
        self.amount = amount
    def display(self):
        print(self.name,self.phone,self.Cid,self.tame,self.amount)
s1 = Order("Salim","iphone",123,"bekar",10000)
s1.display()'''
# function overriding.
'''class Employee:
    def __init__(self,basic_salary):
        self.basic_salary = basic_salary
    def calculate_salary(self):
        print(self.basic_salary)
class Manager(Employee):
    def __init__(self, basic_salary, incr_salary):
        Employee.__init__(self, basic_salary)
        self.incr_salary = incr_salary

    def calculate_salary(self):
        Employee.calculate_salary(self)# super().calculate_salary()
        print(self.basic_salary + self.incr_salary)
m1 = Manager(38000, 38000)
m1.calculate_salary()'''
# or we can write to acess both
'''def calculate_salary(self):
        print(self.basic_salary +self.incr_salary )
m1= Employee(38000)
m1.calculate_salary()
m2= Manager(38000,38000)
m2.calculate_salary()'''
# q.n0 2
# method 1
'''class Vehicle:
    def __init__(self,days):
        self.days = days
    def cal_rent(self):
        pass

class Car(Vehicle):
    def __init__(self,days,rc):
        Vehicle.__init__(self,days)
        self.rc = rc
    def calc_rent(self):
        print(self.days*self.rc)
class Bike(Car):
    def __init__(self,days,rc,bc):
        Car.__init__(self,days,rc)
        self.bc = bc
    def calc_rent(self):
        Car.calc_rent(self)
        print(self.days*self.bc)
o1 = Bike(15,400,600)
o1.calc_rent()
# method2 
class Vehicle:
    def __init__(self,days):
        self.days = days
    def cal_rent(self):
        pass

class Car(Vehicle):
    def __init__(self,days,rc):
        Vehicle.__init__(self,days)
        self.rc = rc
    def calc_rent(self):
        print(self.days*self.rc)
class Bike(Vehicle):
    def __init__(self,days,bc):
        Vehicle.__init__(self,days)
        self.bc = bc
    def calc_rent(self):
        print(self.days*self.bc)
o1 = Car(15,400)
o1.calc_rent()
o2 = Bike(15,600)
o2.calc_rent()
#  Q.no3(M1)
class Temp:
    def __init__(self,temp):
        self.temp = temp
    def calc_hot(self):
        pass
class Faren(Temp):
    def __init__(self, temp, fr):
        Temp.__init__(self,temp)
        self.fr = fr
    def calc_hot(self):
        self.fr = self.temp*9/5 + 32
        print(self.fr)
class Celcius(Temp):
    def __init__(self, temp, cl):
        Temp.__init__(self,temp)
        self.cl = cl
    def calc_hot(self):
        self.cl = (self.temp - 32) * 5 / 9
        print(self.cl)
o1 = Faren(45,0) # or we can write only 45 as arguement when we use fr = none as parameter or we use only temp parameter and set self.fr = none 
o1.calc_hot()
o2 = Celcius(90,0) # or we can write only 90 as arguement when we use cl = none as parameter  or we use only temp parameter and set self.cl = none 
o2.calc_hot()
# note for Q.no3 here zero work as dummy argurment (as place holder) just to satisfy fr and cl in both object no utilisation of 0 it replace when over riding happen(calc_hot call)'''
# '''Method 2
'''class Temp:
    def __init__(self,temp):
        self.temp = temp
    def calc_hot(self):
        pass
class Faren(Temp):
    def __init__(self, temp, fr=None):
        Temp.__init__(self,temp)
        self.fr = fr
    def calc_hot(self):
        self.fr = self.temp*9/5 + 32
        print(self.fr)
class Celcius(Faren):
    def __init__(self, temp,fr=None, cl=None):
        Faren.__init__(self,temp,fr)
        self.cl = cl
    def calc_hot(self):
        Faren.calc_hot(self)
        self.cl = (self.temp - 32) * 5 / 9
        print(self.cl)
obj = Celcius(45,90)# here cant we write (45,0,90,0) it get confused as we have creatd only one object so use default arguement.
obj.calc_hot()
# data hiding
class Employee:
    def __init__(self,_id,__sal):
        self._id = _id
        self.__sal = __sal
    def display(self):
        print(self._id)
        print(self.__sal)
e1 =Employee(12,19500)
e1.display()
print(e1._id)
#print(e1.__sal)# it is outside the class as it is private so we can't access.
class ATM:
    def __init__(self, __pin,a):
        self.__pin = __pin
        self.a = a

    def verify_pin(self):
        self.a = int(input("Enter PIN: "))
        if self.a == self.__pin:
            print("PIN verification successful")
        else:
            print("PIN Invalid")

obj = ATM(1234,0) # we can use also only 1234 when we use default parameter a = none or self.a = none and here zero is dummy arguement and as place holder.
obj.verify_pin()'''
 # question no 4
'''class Mobile:
    def __init__(self,__password,a):
        self.__password = __password
        self.a = a
    def verif_password(self):
        self.a = int(input())
        if self.a == self.__password:
            print("password successful")
        else:
            print("password is not valid")

obj = Mobile(1234,0)
obj.verif_password()'''


'''class Book:
    def __init__(self,_title,__price):
        self._title = _title
        self.__price = __price
    def display(self):
        print(self.__price)
    def update(self,newprice):
        self.__price = newprice
    def disp(self):
        print(self._title)
        print(self.__price)
obj = Book("Python programming", 500)
obj.display()
obj.update(780)
obj.disp()'''


'''class DigitalWallet:
    def __init__(self, __wallet_balance, _owner_name):
        self.__wallet_balance = __wallet_balance
        self._owner_name = _owner_name

    def addmny(self):
        amount = int(input())
        self.__wallet_balance += amount

    def makepay(self):
        pay = int(input())
        if self.__wallet_balance >= pay:
            self.__wallet_balance-= pay
            print(self.__wallet_balance)
        else:
            print("Insufficient balance")
s1 = DigitalWallet(int(input("initial balance: ")),input("Owner Name: "))
s1.addmny()
s1.makepay()'''

class DigitalWallet:
    def __init__(self, __wallet_balance, _owner_name):
        self.__wallet_balance = __wallet_balance
        self._owner_name = _owner_name

    def addmny(self,amount):
        
        self.__wallet_balance += amount

    def makepay(self,pay):
        
        if self.__wallet_balance >= pay:
            self.__wallet_balance-= pay
            print(self.__wallet_balance)
        else:
            print("Insufficient balance")
s1 = DigitalWallet(int(input("initial balance: ")),input("Owner Name: "))# if we interchange the position of arguement it will give error think why and what is the soln.
s1.addmny(int(input()))
s1.makepay(int(input()))


####RRRRRRRRRRR++++++++++++++++++++++================ABSTRACTION+===================================================================
'''from abc import ABC,abstractmethod
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass
    @abstractmethod
    def turn_off(self):
            pass
class Fan(Appliance):
    def turn_on(self):
        print("fan is on")
    def turn_off(self):
        print("fan is off")
class Light(Appliance):
    def turn_on(self):
        print("Light is on")
    def turn_off(self):
        print("Light is off")
class Ac(Appliance):
    def turn_on(self):
        print("Ac is on")
    def turn_off(self):
        print("Ac is off")                
obj = Fan()
obj.turn_on()
obj.turn_off()
obj2= Light()
obj2.turn_on()
obj2.turn_off()   
obj3 = Ac() 
obj3.turn_on()
obj3.turn_off() '''

'''from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def make_payment(self):
        pass
class Creditcard(Payment):
    def make_payment(self):
        pass
    def display(self):
        print("payment through credit card")
class Upi(Payment):
    def make_payment(self):
        pass
    def display(self):
        print("payment through Upi card")
class Atm(Payment):
    def make_payment(self):
        pass
    def display(self):
        print("payment through Atm card")
a =  Creditcard()
a.display()
b = Upi()
b.display()
c = Atm()
c.display()'''
        

from abc import ABC,abstractmethod

class Exam(ABC):
    @abstractmethod
    def display_quest(self):
        pass 
    @abstractmethod
    def check_ansd(self, ans):
        pass
class Mcq(Exam):
    def display_quest(self):
        print("what is output of 3+5")
        print("a,3")
        print("b,4")
        print("c,5")
        print("d,8")
    def check_ansd(self, ans):
        if ans.lower()=="d":
            print("correct answer")
        else:
            print("incorrect")
s1 = Mcq()
s1.display_quest()
kns = input()
s1.check_ansd(kns)
   
class TrueFalse(Exam):
    def display_quest(self):
        print("python is a programming language.")
        print("True")
        print("False")
    def check_ansd(self, ans):
        if ans.lower() == "true":
            print("correct answer")
        else:
            print("incorrect")
s1 = TrueFalse()
s1.display_quest()
kns = input()
s1.check_ansd(kns)

        

             
