count=int(input("Please tell us how amny number you want to Enter:- "))
number=[]

for i in range(count):
 num=float(input("please enter your number (except 0):- "))
 number.append(num)

oprator=input("please enter the sign of function that you happend:- ")
 
if oprator=="+":
     print(int(sum(number)))
     
elif oprator=="*":
     a=number[0]
     for i in number[1:]:
      a*=i
     print(int(a))

elif oprator=="/":
     b=number[0]
     for j in number[1:]:    
      b /=j
     print(b)
      
elif oprator=="-":
    number.sort(reverse=True)
    c=number[0]   
    for f in number[1:]:
     c-=f
    print(c)
elif oprator=="**":
   g=number[0]
   h=number[1] 
   print(g**h)          
else:
     print("done")