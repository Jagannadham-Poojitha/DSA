'''try:
    num=int(input("enter number:"))
    re=10/num
except ZeroDivisionError:
    print("Error:can't divide by zero")
except ValueError:
    print("Error: value error")
finally:
    print("Program ended")'''

#check even or odd
'''n=int(input("enter number:"))
if n%2==0:
    print("Even")
else:
    print("Odd")'''
#if/else
'''def check_num(n):
    if n%2==0:
        print("even")
    else:
        print("odd")
def main():
    n=int(input("Enter number:"))
    check_num(n)
if __name__=="__main__":
    main()'''

#if/else
#find maximum of two numbers
'''def max_of_two_num(n1,n2):
    if n1>n2:
        print(f'{n1} is maximum')
    else:
        print(f'{n2} is maximum')
        
def main():
    n1=int(input('Enter number_1:'))
    n2=int(input('Enter number_2:'))
    max_of_two_num(n1,n2)
    
if __name__=="__main__":
    main()'''
    
#if/elif/else
'''def check_grades(n):
    if n>90:
        print("O")
    elif n>80:
        print("A+")
    elif n>70:
         print("A")
    elif n>60:
         print("B+")
    elif n>50:
         print("B")
    elif n>40:
         print("C")
    else:
         print("Fail")
def main():
    n=int(input('Enter number:'))
    check_grades(n)
if __name__=="__main__":
    main()'''


def calculate_fee(course,marks):
    #Calculating the discount
    
    course=course.strip().title()
    if course=="Ai":
        fee=50000
    elif course=="Web":
        fee=40000
    elif course=="Data Science":
        fee=45000
    else:
        None
    #Applying Discount
    if marks>90:
        print("Discounted applied:5000")
        fee-=5000
    return fee
    
def main():
    print("Student fee Calculator")
    course=input("Enter the course (AI/Web/Data Science:")
    try:
        marks=int(input("Enter marks:"))
        if marks<0 or marks>100:
            print("Invalid Marks. Please enter from 0 -100.")
            return
    except ValueError:
        print("Invalid Input. Marks must be a number")
    fee=calculate_fee(course,marks)
    if fee is None:
        print("Invalid course selected")
    else:
        print("Final Fee:", fee)
if __name__=="__main__":
    main()

    
















































        
































