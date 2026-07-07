class student:
  def __init__ (self,name,age,address,matricNumber,course,school):
    self.name = "mercy"
    self.age = "20"
    self.address ="oyo state"
    self.matricNumber = "009"
    self.course = "foodScience"
    self.school = "lautech"

    def greet(self):
        print("Hello, my name is", self.name)
        print("I am", self.age, "years old.")
        print("I am from", self.address)
        print("My matric number is", self.matricNumber)
        print("I study", self.course)
        print("My school name is", self.school)

student = ("Mercy",20,"Oyo","009","Food Science","lautech")

student.greet()