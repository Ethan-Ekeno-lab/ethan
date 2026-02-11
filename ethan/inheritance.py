#parent/super class
class animal:
    isMammal = True

    def Speak(self):
        print("animal is speaking")

    def move(self):
        print("animal is moving")
#child/sub class
class cat(animal):
    def sound(self):
        print("cat is meowing")
    def climb(self):
        print("cat is climbing a tree")

class horse(animal):
    hasTail = True

    def Neigh(self):
        print("horse is neighing")

a = animal()
a.


c = cat()
c.

h = horse()



