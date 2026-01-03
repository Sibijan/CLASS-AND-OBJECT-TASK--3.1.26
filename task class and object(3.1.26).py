#task 1:
print("-------------------------TASK 1-------------------------------")



class circle:
    def area(self,r):
        return (3.14*r**2)
    def perimeter(self,r):
        return (2*3.14*r)
oj=circle()
print("AREA OF THE CIRCLE:",oj.area(3))
print("PERIMETER OF THE CIRCLE:",oj.perimeter(3))


#task 2:
print("------------------------------TASK 2---------------------------------")



class person:
    def __init__(self,name,country,dob):
        self.peyar_enna = name
        self.entha_nadu = country
        self.perantha_year = dob
    def age(self):
        return 2026 - self.perantha_year
    
zudo=person("sibijan","India",2002)
print("NAME:",zudo.peyar_enna)
print("COUNTRY:",zudo.entha_nadu)
print("BIRTH_YEAR:",zudo.perantha_year)


print("AGE OF YOURS:",zudo.age())


#task 3:
print("----------------------------------TASK 3-----------------------------------")


class calculator:
    def __init__(self,a,b):
        self.a_value=a
        self.b_value=b
    def add(self):
        print("ADDITION OF GIVEN NUMBERS IS:",self.a_value + self.b_value)
    def sub(self):
        print("SUBSTRACTION OF GIVEN NUMBERS IS:",self.a_value - self.b_value)
    def mul(self):
        print("MULTIPLICATION OF GIVEN NUMBERS IS:",self.a_value * self.b_value)
    def div(self):
        print("DIVISION OF GIVEN NUMBERS IS:",self.a_value / self.b_value)

        
c=calculator(10,2)
c.add()
c.sub()
c.mul()
c.div()




















        








