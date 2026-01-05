class Person:
  def __init__(self, name):
    self.name = name
    #this is a percentage of the value of the player available
    self.ratio = 100
    #this is which players and what percentages are made of it
    self.madeof = []

  #function that edits the .madeof
  def tradedFor(self, Person):
    #append the name of the player traded using the obj for to the madeof list
    self.madeof.append([Person.name, Person.ratio])
    self.ratio = 0
      
p1 = Person("Jalen Brunson")
p2 = Person("Immanuel Quickly")

p1.tradedFor(p2)   

print(p1.name)
print(p1.ratio)
print(p1.madeof)