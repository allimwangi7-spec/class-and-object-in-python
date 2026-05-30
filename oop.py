""" 

A class is a blueprint of an object. 
An object is an isntance of a class
Importance of classes:
 They: -Organize code 
        -Reuse code 
        -Reduce repetition
        -Improve redability
        -Model real world system

Constructot
-It automatically runs when an object is created
Self
-It refers to the current object
    
     """

class person:
    def __init__(self, name, age):
       self .name = name
       self.age = age

person1=person("James Karakacha",30)
person2=person("Elvis Maina",45)
print(person1.name)
print(person1.age)