class dog:
    speicies="dogs"
    def __init__ (self,name,color):
        self.name=name
        self.color=color
bulldog=dog("bulldog",40)
pug=dog("pug",45)
print("the name of the dog is",bulldog.name)
print("the age of the dog is",bulldog.color)
print("the name of the dog is",pug.name)
print("the age of the dog is",pug.color)
print("both are",bulldog.speicies)
