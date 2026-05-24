#loops
#for,while,range,break,continue,pass
#for loop
'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''a=[10,30,40,70,90]
for i in a:
    print(i,end="  ")'''

'''a=(3,4,5,6,7,8)
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a={4,5,6,7,8,9}
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''d={"year":2026, "month":5,"date":7}
for i in d:
    print(i)
for i in d.keys():
    print(i)
    print(type(d))
    print(type(i))
for i in d.values():
    print(i)
    print(type(d))
    print(type(i))
for i in d.items():
    print(i)
    print(type(d))
    print(type(i))'''

'''a="codegnan"
for i in a:
    print(i,end=" ")
    print(type(a))
    print(type(i))'''

'''a=["apple","banana","mango"]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[3,5.6,"bhavya",9+10j,True,False]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

#upper
'''a=["codegnan","python","course"]
for i in a:
    print(i.upper(),end="  , ")'''

'''a=["codegnan","python","course"]
b=str(a)
c=b.upper()
print(c)'''

#while loop
'''a=10
while a<1:
    print("true")'''

'''a=20
while a>1:
    print(a)'''

'''a=20
while a>1:
    print(a)
    a=a-1'''

'''a=20
while a>=1:
    print(a)
    a=a-1'''

'''a=30
while a>1:
    a=a-1
    print(a)'''

'''a=20
while a>4:
    a=a-1
    print(a)'''

'''a=10
while a>1:
    print(a)
    a+=1'''

'''a=1
while a<10:
    print(a)
    a+=1'''

'''a=10
while a>1:
    print(a)
    a-=1'''


#voting
'''while True:
    age=int(input("Enter the age"))
    if age>=18:
        print("eligible for vote")
    else:
        print("not eligible for vote")'''

#even or odd
'''while True:
    num=int(input("enter the number"))
    if num%2==0:
        print("it is even")
    else:
        print("it is odd")'''

#range()
#start-stop-step
'''for i in range(10):
 print(i)'''

'''for i in range(1,16):
    print(i)'''

'''for i in range(5,26):
    print(i)'''

'''for i in range(2,20,2):
    print(i)'''

'''for i in range(0,30,3):
    print(i)'''

'''for i  in range(5,50,5):
    print(i)'''

#student-marks
'''while True:
    marks=int(input("enter the number"))
    if marks in range(91,101):
        print("Grade A")
    elif marks in range(81,91):
        print("Grade B")
    elif marks in range(71,81):
        print("Grade C")
    elif marks in range(50,71):
        print("Grade D")
    else:
        print("Fail,study well.......")'''

#break
'''a=30
while a>5:
    print(a)
    a=a-1
    if a==15:
        break'''

'''a=30
while a>5:
    a=a-1
    if a==15:
        break
    print(a)'''

'''for i in range(19):
    if i==10:
        break
    print(i)'''

'''a="python"
if a=="h":
    break
    print(a)'''#error

'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''

#continue
'''a=20
while a>1:
    print(a)
    a=a-1
    if a==10:
        continue'''

'''a=20
while a>1:
    a=a-1
    if a==10:
        continue
    print(a)'''

#pass
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==5:
        pass'''

'''for i in range(5):
    if i==2:
        pass
    print(i)'''




 

    
    
    

          

    

    
