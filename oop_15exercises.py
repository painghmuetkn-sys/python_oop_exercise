# class Robot:
#     pass

# robot1 = Robot()    

# class Cup:
#     color = "White"

# cup1 = Cup()
# cup2 = Cup()

# print(cup1.color)
# print(cup2.color)    

# class Student:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

# student1 = Student("Aye",17)
# student2 = Student("Min",19)

# print(student1.name, student1.age)
# print(student2.name, student2.age)

# class Member:
#     def __init__(self, name, city, age=18):
#         self.name = name
#         self.city = city
#         self.age = age

# member1 = Member("Nila", "Yangon")
# member2 = Member("Ko", "Mandalay", 22)

# print(member1.name, member1.city, member1.age)
# print(member2.name, member2.city, member2.age)

# class Pet:
#     def __init__(self, name):
#         self.name = name

# pet1 = Pet("Milo")
# print(pet1.name)

# class Profile:
#     def __init__(self, name, age, city):
#         self.name = name 
#         self.age = age
#         self.city = city

# profile = Profile("Thiri", 20, "Bago")
# profile.age = 21
# profile.hobby = "drawing"
# del profile.city

# print(profile.name, profile.age, profile.hobby)


# class Car:
#     brand = "Toyota"

# car1 = Car()
# car2 = car1
# del car1

# print(car2.brand)


# class Student:
#     school ="North School"

#     def __init__(self, name):
#         self.name = name

# student1 = Student("Aye")
# student2 = Student("Min")
# Student.school = "West School"

# print(student1.name, student1.school)
# print(student2.name, student2.school)


# class Player:
#     team = "Blue"

# player1 = Player()
# player2 = Player()
# player1.team = "Red"
# Player.team = "Green"

# print(player1.team)
# print(player2.team)
# print(Player.team)

# del player1.team
# print(player1.team)

# class Book:
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages

#     def __str__(self):
#         return f"{self.title} - {self.pages} pages"

# book = Book("Python Basics", 120)
# print(book)
# print(str(book))


# class Student:
#     def __init__(self, name):
#         self.name = name

#     def greet(self):
#         return f"Hello, {self.name}!"

#     def welcome(self):
#         print(self.greet())
#         print("Welcome to class.")

# student = Student("Aye")
# student.welcome()


# class BillCalculator:
#     def total(self, price, quantity):
#         return price * quantity

#     def discount(self, total, amount):
#         return total - amount 

# calculator = BillCalculator()
# subtotal = calculator.total(12, 3)
# final_total = calculator.discount(subtotal, 5)

# print(subtotal)
# print(final_total)


# class GamePlayer:
#     def __init__(self, name, score=0):
#         self.name = name
#         self.score = score

#     def add_points(self, points):
#         self.score += points

#     def get_into(self):
#         return f"{self.name}: {self.score} points"

# player1 = GamePlayer("Aye")
# player2 = GamePlayer("Min")
# player1.add_points(10)
# player1.add_points(5)

# print(player1.get_into())
# print(player2.get_into())


# class Playlist:
#     def __init__(self, name):
#         self.name = name
#         self.songs = []

#     def add_song(self, song):
#         self.songs.append(song)

#     def remove_song(self, song):
#         if song in self.songs:
#             self.songs.remove(song)

#     def show_songs(self):
#         print(f"{self.name}:")
#         for song in self.songs:
#             print(f"- {song}")

# playlist = Playlist("Study")
# playlist.add_song("Sunrise")
# playlist.add_song("Moonlight")
# playlist.remove_song("Sunrise")
# playlist.show_songs()


# class Badge:
#     def __init__(self, name):
#         self.name = name 

#     def show(self):
#         print(self.name)
        
#     def __str__(self):
#         return f"Badge: {self.name}"

# badge1 = Badge("Aye")
# badge2 = Badge("Min")
# badge1.show()

# del Badge.show
# print(badge1)
# print(badge2)


# def my_function(name,/):
#     print("Hello", name)

# my_function("Emil")

# def my_function(name):
#     print("Hello", name)

# my_function(name = "Emil")


# def my_function(*numbers):
#     total = 0 
#     for num in numbers:
#         total += num 
#     return total

# print(my_function(1,2,3))
# print(my_function(10,20,30,40))
# print(my_function(5))



# def my_numbers(*numbers):
#     total = 0 
#     for num in numbers:
#         total += num
#     return total

# print(my_numbers(5,3))
# print(my_numbers(-2,7))


# def names(greeting, name):
#     return f"'{greeting}, {name}!'"


# print(names("Hello","Aung"))
# print(names("Hello","Su"))

# def is_even(number):
#     return number % 2 == 0 

# print(is_even(8))
# print(is_even(7))
# print(is_even(0))



# Another 15 Exercises

# #1
# def minutes_to_seconds(minutes):
    
#     return(minutes * 60)
        
# print(minutes_to_seconds(3) + minutes_to_seconds(2))


# #2
# def delivery_total(subtotal,fee=40,free_at=500):
    

#     if subtotal >= free_at:
#         return(subtotal)
    
#     else:
#         return(subtotal + fee)

# print(delivery_total(499)) # 539
# print(delivery_total(500)) # 500
# print(delivery_total(free_at=800, subtotal=500, fee=25)) # 525


# #3
# def split_bill(total,/,*,people):
#     return total / people 

# print(split_bill(120, people=4)) # 30.0
# split_bill(total=120, people=4) # TypeError
# split_bill(120, 4) # TypeError



# #4
visits = 10

# def visit():
#     global visits
#     visits += 1
#     return visits

# print(visit())
# print(visit())
# print(visits)


# #5
# def make_tally(start=0):
    

#     def add(amount=1): 
#         nonlocal start 
#         start += amount
#         return start 
#     return add

# red = make_tally()
# blue = make_tally(10)
# print(red(), red(2)) # 1 3
# print(blue(), red()) # 11 4


# #6
# class Player:
#     def __init__(self,name,level = 1):
#         self.name = name
#         self.level = level

# a = Player("Mai")
# b = Player("Nok", level=3)
# a.name = "Mali"
# print(a.name, a.level) # Mali 1
# print(b.name, b.level) # Nok 3


# #7
# class Player:
#     def __init__(self,name,level = 1):
#         self.name = name
#         self.level = level
#         self.points = 0
    
#     def earn(self,amount):
#         self.points += amount


#     def spend(self,amount):
#         if self.points >= amount:
#             self.points -= amount
#             return True
        
#         else:
#             return False

# a, b = Player("Mai"), Player("Nok")
# a.earn(2)
# a.earn(3)
# print(a.spend(6), a.points, b.points) # False 5 0
# print(a.spend(5), a.points) # True 0


# #8
# class TransitPass:
#     fare = 30 
#     def cost(self,rides):
#         return self.fare * rides 

# a, b = TransitPass(), TransitPass()
# b.fare = 20
# TransitPass.fare = 35
# print(a.cost(2), b.cost(2)) # 70 40
# del b.fare
# print(a.cost(2), b.cost(2)) # 70 70


# #9
# class TaskList:
#     def __init__(self):
#         self.tasks = []

#     def add(self, task):
#         self.tasks.append(task)

# home, school = TaskList(), TaskList()
# home.add("Buy rice")
# print(home.tasks)
# print(school.tasks)


# #10
# class OrderLine:
#     def __init__(self, name, unit_price, quantity=1):
#         self.name = name
#         self.unit_price = unit_price
#         self.quantity = quantity

#     def subtotal(self):
#         return self.unit_price * self.quantity

#     def __str__(self):
#         return f"{self.name} x{self.quantity} = {self.subtotal()}"

# line = OrderLine("Tea", 60, 2)
# print(line) # Tea x2 = 120
# line.quantity = 3
# print(line.subtotal()) # 180
# print(line) # Tea x3 = 180



# #11
# class Student:

#     def __init__(self, student_id, name):
#         self.student_id = student_id
#         self.name = name
    
#     def __eq__(self, other):
#         return self.student_id == other.student_id 

#     def __repr__(self):
#         return f"Student({self.student_id}, '{self.name}')"

# a = Student(42, "Mai")
# b = Student(42, "Mali")
# c = Student(43, "Mai")
# print(a == b) # True
# print(a == c) # False
# print(repr(a)) # Student(42, 'Mai')



# #12
# class Duration:
#     def __init__(self, minutes, seconds):
#         self.minutes = minutes + (seconds // 60)
#         self.seconds = seconds % 60

#     def __add__(self, other):
#         return Duration(self.minutes + other.minutes, self.seconds + other.seconds) 

#     def __lt__(self, other):
#         return (self.minutes * 60 + self.seconds) < (other.minutes * 60 + other.seconds)

#     def __str__(self):
#         return f"{self.minutes}m {self.seconds}s"

# a = Duration(1, 50)
# b = Duration(0, 25)
# total = a + b
# for duration in sorted([total, a, b]):
#     print(duration)



# #13
# class GuestList:

#     def __init__(self):
#         self.guests = set()

#     def invite(self, name):
#         self.guests.add(name.lower())
    
#     def __len__(self):
#         return len(self.guests)

#     def __contains__(self, name):
#         return name.lower() in self.guests


# guests = GuestList()
# guests.invite("Mali")
# guests.invite("mali")
# guests.invite("Nok")

# print(len(guests)) # 2
# print("MALI" in guests) # True
# print("Mal" in guests) # False



# #14
# class RunningAverage:

#     def __init__(self):
#         self.numbers = []

#     def __call__(self,my_numbers):
#         self.numbers.append(my_numbers)
#         return sum(self.numbers) / len(self.numbers)
    

# a, b = RunningAverage(), RunningAverage()

# print(a(10), a(20)) # 10.0 15.0
# print(b(100), a(30)) # 100.0 20.0


      

# #15 
def delevery_total(subtotal, fee=40, free_at=500):
    if subtotal >= free_at:
        return subtotal
    return subtotal + fee

class OrderLine:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty =qty

    def subtotal(self):
        return self.price * self.qty
class Cart:
    def __init__(self):
        self.lines = []

    def add(self, line):
        self.lines.append(line)

    def subtotal(self):
        return sum (line.subtotal() for line in self.lines)

    def __len__(self):
        return len(self,lines)

    def total(self, fee = 40, free_at = 500):
        sub = self.subtotal()
        if sub == 0:
            return 0
        return delivery_total(sub, fee=fee, free_at=free_at)

cart, other = Cart(), Cart()

cart.add(OrderLine("Tea", 60, 2))
print(cart.subtotal(), cart.total()) # 120 160

cart.add(OrderLine("Rice", 190, 2))
print(len(cart), cart.subtotal(), cart.total()) # 2 500 500

print(cart.total(free_at=600), other.total()) # 540 0