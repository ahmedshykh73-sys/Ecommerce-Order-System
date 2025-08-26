class Book:
    def __init__(self,title,author,pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f'{self.title} by {self.author}'

    def __repr__(self):
        return f"Book(title={self.title},author={self.author}, pages = {self.pages})"
    
class Vector:
    def __init__(self,x , y):
        self.x=x
        self.y=y
    
    def __add__(self,other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __repr__(self):
        return f"Vector ({self.x}, {self.y})"
    
class Playlist:
    def __init__(self,):
        self.songs =[]

    def add(self,songs):
        self.songs.append=songs
        
    
    def __len__(self):
        return len (self.songs)
    
class Student:
    def __init__(self, name,marks):
        self.name =name
        self. marks = marks
    def __gt__ (self, other):
        return self.marks > other.marks
        
    def __lt__ (self, other):
        return self.marks < other.marks
    def __repr__(self):
        return f"Student('{self.name}', {self.marks})"
    
class Team:
    def __init__(self):
        self.players = []

    def add(self,players):
        self.players.append=players
        
    def __getitem__(self,index):
        return self.players[index]
    
    def __setitem__ (self, index, value):
        self.players[index] = value

    def __repr__(self):
        return f"Team ({self.players})"
    
Book1 = Book ("The Economist book is written", "Adam Smith", 805)
print(str(Book1))
print(repr(Book1))

Vector1 = Vector (13+14, 12+19)
print(repr(Vector1))

song1= Playlist(["song A", "song B"])
print(len(song1))

st1= Student("Ahmed", 98)
st2= Student("Shajeel", 76)
print(st1>st2)
print(st1<st2)

T1 =Team(["Pakistan", "India"])
print(T1[1])