class Pet:
    def __init__(self,name,health,hunger,energy):
        self.name=name
        self.health=health
        self.hunger=hunger
        self.energy=energy 
    def show_status(self):
        print("Name :",self.name)
        print("Health :",self.health)
        print("Hunger :",self.hunger)
        print("Energy :",self.energy)
    def feed(self):
        self.health +=5
        self.hunger -=10
        print("Pet has been feed!")
    def play(self):
        self.health += 10
        self.energy -= 15
        print("Pet is playing")
    def sleep(self):
        self.health += 5
        self.energy += 20
        print("the pet is sellping")
pet1=Pet("tommy",80,20,60)
while True:
    print("1 . feed pet")
    print("2  . play pet")
    print("3  . sleep pet")
    print("4  .  show status")
    print("5  .  exit")
    choice=input("enter your choice: ")
    if choice == "1":
        pet1.feed()
    elif choice =="2":
        pet1.play()
    elif choice == "3":
        pet1.sleep()
    elif choice =="4":
        pet1.show_status()
    else:
        print("exit")
