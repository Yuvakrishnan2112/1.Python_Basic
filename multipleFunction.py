class multipleFunction():
    def Subfields():
        list=['Machine Learning','Neural Networks','Vision','Robotics','Speech Processing','Natural Language Processing']
        print("Sub-fields in AI are:")
        for a in list:
            print(a)
    def OddEven():
        a=int(input("Enter a number: "))
        if(a%2)==0:
            print(a,"is Even Number")
            message="Even Number"
        else:
            print(a,"is Odd Number") 
            message="Odd Number"
        return message
    def Eligible():
        Gender=input("Your Gender:")
        Age=int(input("Your Age:"))
        if(Age>=18):
            print("ELIGIBLE")
            message="ELIGIBLE"
        else:
            print("Not ELIGIBLE")
            message="NOT ELIGIBLE"
        return message
    def percentage():
        sub1=int(input("Subject1= "))
        sub2=int(input("Subject2= "))
        sub3=int(input("Subject3= "))
        sub4=int(input("Subject4= "))
        sub5=int(input("Subject5= "))
        print("Total : ", sub1+sub2+sub3+sub4+sub5)
        print("Percentage : ", (sub1+sub2+sub3+sub4+sub5)/5) 
    def triangle():
        H1=int(input("Height:"))
        B=int(input("Breadth:"))
        print("Area formula: (Height*Breadth)/2")
        Area=(H1*B)/2
        print("Area of Triangle:",Area)
        Height1=int(input("Height1"))
        Height2=int(input("Height2"))
        Breadth=int(input("Breadth"))
        print("Perimeter formula: Height1+Height2+Breadth")
        peri=Height1+Height2+Breadth
        print("Perimeter of Triangle :",peri)