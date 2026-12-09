# #1
# class Plant:
#     def __init__(self,name,watered=False):
#         self.name = name
#         self.watered = watered

# basil = Plant("Basil")
# other = Plant("Basil")
# alias = basil
# alias.watered = True
# print(basil.watered, other.watered) # True False
# del alias
# print(basil.name) # Basil


# #2
# class Thermostat:
#     def __init__(self, target):
#         self.target = target
#     def adjust(self, degrees):
#         self.target = self.target + degrees

# room = Thermostat(20)
# room.adjust(3)
# print(room.target) # 23 after the fix
# room.adjust(-1)
# print(room.target) # 22 after the fix



# #3
# class Badge:
#     issued = 0
#     def __init__(self, name):
#         self.name = name 
#         Badge.issued = Badge.issued + 1
#         self.number = Badge.issued



# a = Badge("Mai")
# b = Badge("Nok")
# print(a.number, b.number, Badge.issued) # 1 2 2
# c = Badge("Kit")
# print(a.number, c.number, Badge.issued) # 1 3 3



# #4
# class BookCopy:
#     def __init__(self, title):
#         self.title = title 
#         self.borrower = None

#     def borrow(self, name):
#         if self.borrower == None:
#             self.borrower = name
#             return True
        
#         else :
#             return False

#     def return_book(self, name):
#         if self.borrower == name:
#             self.borrower = None
#             return True
        
#         else:
#             return False

# book = BookCopy("Moon Atlas")
# print(book.borrow("Mai"), book.borrow("Nok")) # True False
# print(book.return_book("Nok"), book.borrower) # False Mai
# print(book.return_book("Mai"), book.borrower) # True None
# print(book.borrow("Nok")) # True



# #5
# class Elevator:
#     def __init__(self, top_floor):
#         self.top_floor = top_floor
#         self.floor = 0 

#     def go_to(self, floor):
#         if 0 <= floor <= self.top_floor:
#             self.floor = floor
#             return True

#         else:
#             return False
    
#     def up(self):
#         return self.go_to(self.floor + 1)

#     def down(self):
#         return self.go_to(self.floor - 1)
        

# lift = Elevator(2)

# print(lift.down(), lift.floor) # False 0
# print(lift.go_to(1), lift.up(), lift.floor) # True True 2
# print(lift.up(), lift.floor) # False 2
# print(lift.down(), lift.floor) # True 1        



# #6
# class BusRoute:
#     def __init__(self, number, destination):
#         self.number = number
#         self.destination = destination

#     def __str__(self):
#         return f"Bus {self.number} to {self.destination}"
    
#     def __repr__(self):
#         return f"BusRoute({self.number}, {self.destination!r})"

# route = BusRoute(7, "Central Station")

# print(route) # Bus 7 to Central Station
# print([route]) # [BusRoute(7, 'Central Station')]



# #7
# class RaceResult:
#     def __init__(self, name, seconds):
#         self.name = name 
#         self.seconds = seconds

#     def __lt__(self, other):
#         if self.seconds < other.seconds:
#             return True
        
#         elif self.seconds == other.seconds:
#             return self.name < other.name 

#         else:
#             return False

# results = [
# RaceResult("Nok", 12),
# RaceResult("Mai", 12),
# RaceResult("Kit", 10),
# ]

# for result in sorted(results):
#     print(result.name)



# #8
# class Move:
#     def __init__(self, dx, dy):
#         self.dx = dx 
#         self.dy = dy

#     def __add__(self, other):
#         return Move(self.dx + other.dx, self.dy + other.dy)

#     def __eq__(self, other):
#         return self.dx == other.dx and self.dy == other.dy

# first = Move(2, 1)
# second = Move(-2, 4)
# combined = first + second

# print(combined == Move(0, 5)) # True
# print(combined == Move(5, 0)) # False
# print(first.dx, first.dy) # 2 1


# #9
# class StampCard:
#     def __init__(self, stamps_needed):
#         self.stamps_needed = stamps_needed
#         self.stamps = 0

#     def __call__(self):
#         self.stamps += 1
        
#         if self.stamps >= self.stamps_needed:
#             self.stamps = 0 
#             return True 

#         else:
#             return False

# card = StampCard(3)

# print(card(), card(), card()) # False False True
# print(card(), card.stamps) # False 1



# #10
class Booking:
    def __init__(self, title, start, end):
        self.title = title 
        self.start = start
        self.end = end
    
    def covers(self, hour):
        if self.start <= hour < self.end:
            return True 

        else:
            return False
    
class Schedule:
    def __init__(self):
        self.bookings = []

    def add(self, booking):
        for existing in self.bookings:
            for hour in range(booking.start, booking.end):
                if existing.covers(hour):
                    return False
        self.bookings.append(booking)
        return True
    
    def __len__(self):
        return len(self.bookings)

    def __contains__(self, hour):
        for booking in self.bookings:
            if booking.covers(hour):
                return True
        return False

day = Schedule()
print(day.add(Booking("Python", 9, 11))) # True
print(day.add(Booking("Workshop", 8, 12))) # False
print(day.add(Booking("Practice", 11, 12))) # True
print(len(day), 8 in day, 11 in day, 12 in day) # 2 False True False