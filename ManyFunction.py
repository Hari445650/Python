list=[1,2,3,4,5,6]
class Allfunctions():
    def SubfieldsInAI():
        print("Sub-fields in AI are:")
        for SubAI in list:
            if(SubAI==1):
                print("Machine Learning")
            elif(SubAI==2):
                print("Neural Network")
            elif(SubAI==3):
                print("Vision")
            elif(SubAI==4):
                print("Robotics")
            elif(SubAI==5):
                print("Speech Processing")
            else:
                print("Natural language Processing")
    def OddEven():
        num=int(input("Enter the number:"))
        if(num%2==0):
            print(num,"is even number")
        else:
            print(num,"is odd number")
    gender1='Male'
    gender2='female'
    def ElegibilityForMarriage():
        Gender=input("Your Gender:")  
        age=int(input("Your Age:"))
        if(age>20):
            print("Eligible")
        elif(age>17):
            print("Eligible")
        else:
            print("Note Eligible")  
    def FindPercent():
        sub1=int(input("subject1:"))
        sub2=int(input("subject2:"))
        sub3=int(input("subject3:"))
        sub4=int(input("subject4:"))
        sub5=int(input("subject5:"))
        print("Total:",sub1+sub2+sub3+sub4+sub5)
        percentage=(480/500)*100
        print("percentage:",(percentage),"%")
    def MathsFormulas():
        Height=int(input("Height:"))
        Breadth=int(input("Breadth:"))
        Area_formula=(Height*Breadth)/2
        print("Area of Triangle:",Area_formula)
        Height1=int(input("Height1:"))
        Height2=int(input("Height2:"))
        Breadth=int(input("Breadth:"))
        perimeter_formula=Height1+Height2+Breadth
        print("Perimeter of Triangle:",perimeter_formula)