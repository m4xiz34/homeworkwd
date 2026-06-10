class dog:
    
    species = "dog"
    
    def __init__(self, name, breed):
    
     self.name = name
     self.breed = breed
    
Max=dog("Max","German Shepard")
Daisy=dog("Daisy","Chiwauwa")

print("Max is a {}".format(Max.species))
print("Daisy is also a {}".format(Daisy.species))

print("\nMax is a {}".format(Max.breed))
print("Daisy is a {}".format(Daisy.breed))

print("\nMax is brown in colour, while Daisy is Orange.")
