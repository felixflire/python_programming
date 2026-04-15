class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def bark(self):
        print(f'{self.name} says woof! I am {self.age} years old.')

dog_1=Dog('subeer',19)
dog_2=Dog('jeki',18)

dog_1.bark()
dog_2.bark()