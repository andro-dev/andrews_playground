from _playground.andrews_playground._temp.dogs import dogs


class Animal:
    def __init__(self, name, diet="Not specified"):
        self.name = name
        self.diet = diet

    def speak(self):
        print(f"I'm {type(self)} called {self.name} and I don't know how to speak.")


class Dog(Animal):
    def __init__(self, name, diet, breed=""):
        super().__init__(name, diet)
        self.breed = breed

    def __repr__(self):
        return f"name:{self.name!r}, breed:{self.breed!r}, diet:{self.diet}"

    def speak(self):
        print(f"Woof! I'm a dog named {self.name}.")


class Cat(Animal):
    def __init__(self, name, diet, breed=""):
        super().__init__(name, diet)
        self.breed = breed

    def speak(self):
        print(f"Meow! I'm a cat named {self.name}.")

    def __repr__(self):
        return f"name:{self.name!r}, breed:{self.breed!r}, diet:{self.diet}"


class Fish(Animal):
    def __init__(self, name, type):
        super().__init__(name)
        self.type = type

    # def speak(self):
    #     print(f"Blub! I'm a fish named {self.name}.")


cats = []
animals = []
fishes = []

names = ["Obie Wan", "Angel", "Rover", "Fido", "Lassie", "Sparky"]
breeds = ["Aussie", "Coonhound", "Shepherd", "Bulldog", "Collie", "Poodle"]
diets = ["Meat", "Bones", "Dog food", "Chicken", "Beef", "Fish"]
for i in range(2):
    dog = Dog(name=names[i], diet=diets[i], breed=breeds[i])
    # breakpoint()
    # # print(vars(dog))
    # print(type(dog.speak))
    # print(type(dog).speak)
    dogs.append(dog)
    print("dog", i + 1, "added!")
print()

names = ["Whiskers", "Mittens", "Shadow", "Simba", "Lily", "Oscar"]
breeds = ["Siamese", "Maine Coon", "Ragdoll", "Bengal", "Scottish Fold", "Bombay"]
diets = ["Fish", "Chicken", "Insects", "Beef", "Salmon", "Tuna"]

for i in range(2):
    cat = Cat(name=names[i], diet=diets[i], breed=breeds[i])
    cats.append(cat)
    print("cat", i + 1, "added!")
print()


names = ["Bubbles", "Finley", "Splash", "Dory", "Marlin", "Guppy"]
spicies = ["Goldfish", "Betta", "Guppy", "Clownfish", "Angelfish", "Tetra"]

for i in range(2):
    fish = Fish(name=names[i], type=spicies[i])

    fishes.append(fish)
    print("fish", i + 1, "added!")
print()

animals.extend(dogs)
animals.extend(cats)
animals.extend(fishes)


for animal in animals:
    animal.speak()
