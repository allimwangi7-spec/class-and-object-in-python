class car:
    def __init__(self, make, model):
        self.make=make
        self.model=model

    def details(self):
        print(f" car make is {self.make}, model is {self.model}")
Nissan =car("Nissan", "Suv")
toyota=car("Toyota","station wagon")
Nissan.details()
toyota.details()