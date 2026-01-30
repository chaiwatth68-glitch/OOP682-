class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    def info(self):
        print(f"Name pet: {self.name} age: {self.age} years old")
        
    def __str__(self):
        return f"Name pet: {self.name} age: {self.age} years old"
def main():
    print("-"*30)

    my_dog = Dog("ice",19)
    my_dog.info()
    
    
    your_dog = Dog("guy",8)
    your_dog.info()
    
    print("-"*30)
    print(my_dog)


if __name__ == "__main__":
    main()
