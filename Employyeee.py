class employee():
    def __init__(self,name,age,id,salary):
        self.name=name
        self.age=age
        self.salary=salary
        self.id=id

emp1 = employee("pogi",22,1000,1234)
emp2 = employee("warren",23,5000,2234)
emp3 = employee("wai",25,7000,2534)
emp4 = employee("ren",27,8000,2734)
print(emp2.__dict__)#Prints dictionary