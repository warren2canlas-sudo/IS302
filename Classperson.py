class Person:
    def __init__(self, name, age) :
        self.name = name
        self.age = age
    def speak(self):
        print(f"Hello! My name is {self.name}. I am {self.age} years old.")


        Wai = Person ("wai",20)
        Lovelace = Person ("lovelace",29)
        Canlas = Person ("canlas",25)

        Wai.speak()
        Lovelace.speak()
        Canlas.speak()



