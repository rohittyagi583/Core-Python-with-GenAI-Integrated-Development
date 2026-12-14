class Audio:
    dog="woof"
    lion="roar"
class Dog(Audio):
    def sound(self):
        return self.dog

class Lion(Audio):
    def sound(self):
        return self.lion    
obj = Dog()
print(obj.sound())
obj2 = Lion()
print(obj2.sound()) 
print(Lion.__mro__)
    