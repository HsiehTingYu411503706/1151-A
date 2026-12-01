class Dog:

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def bark(self):
        return f"{self.name} the {self.breed} says Woof!"


def main():
    name, breed = input().split()
    dog = Dog(name, breed)
    print(dog.bark())


if __name__ == "__main__":
    main()
