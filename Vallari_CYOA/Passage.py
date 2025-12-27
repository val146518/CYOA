class Passage:

   
#This is the constructor to make a passage
    def __init__(self, title, desc, choice):
        self.title = title #For the developer to use throughout the code
        self.desc = desc #What the player sees when they choose something
        self.choice = choice #Choices the player gets

#Create a container that holds eligible choices

    def get_choice(self):
        return self.choice

    def get_desc(self):
        return self.desc

    pass