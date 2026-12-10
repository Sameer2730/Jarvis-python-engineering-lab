gitname="sameer"
age=21
branch="aiml"
print(name)
print(age)
print(branch)

print("##################################################################################")

# number1=int(input("enter a number here:",))
# number2=int(input("enter a number here:",))
# print(number1+number2)
# print(number1-number2)
# print(number1*number2)
# print(number1**number2)
# print(number1/number2)
# print(number1//number2)
# print(number1%number2)

print("##################################################################################")

number="2027"
number=int("2027")
result=number+3
print(result)

print("##################################################################################")
length=20
bredth=40
height=10
result=length*bredth*height
print(result)
print("##################################################################################")
marks1=60
marks2=90
marks3=85
marks4=65
marks5=90
total_marks=marks1+marks2+marks3+marks4+marks5
average_marks=total_marks/5
print(total_marks)
print(average_marks)
print("##################################################################################")
a=100
b=9.2
c="sameer"
d=True
e=False
f=None
g=[10,20,30,40,50]
h={20,30,40,50,60}
i=(10,20,30,40,50)
j={"name":"sameer","age":21}
k=5+3j
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))
print(type(h))
print(type(i))
print(type(j))
print(type(k))
print("##################################################################################")
age=21
print(type(age))
print(isinstance(age,int))
print("##################################################################################")
# bill calculator using input and output statements
# item=input("enter a item here:",)
# price=float(input("enter a price here:",))
# quantity=int(input("enter a quantity here:",))
# sub_total=price*quantity
# gst=sub_total*0.05
# total=sub_total+gst
# print("\n---------bill--------")
# print("item", item)
# print("price", price)
# print("quantity", quantity)
# print("sub_total", sub_total)
# print("gst", gst)
# print("final_bill", total)
print("##################################################################################")
a=10
b=2.4
result=a+b
print("result:",result)
print("data type:",type(result))
print("##################################################################################")
# CONDITIONAL STATEMENTS
age=21
if age>=20:
    print(age)
print("##################################################################################")
age=30
if age>=25:
    print("he is adult")
else:
    print("he is oldman")
print("##################################################################################")
balance=5000
if balance>=2500:
    print("balance is deposited succesfully")
else:
    print("transaction failed insufficient balance")
print("##################################################################################")
marks=90
if marks>=90:
    print("he is topper")
elif marks>=80:
    print("he is good average student")
elif marks>=70:
    print("he is average student")
else:
    print("he is duller and failed exam")
print("##################################################################################")
logged_in=True
is_admin=True
if logged_in:
    if is_admin:
        print("admin access")
    else:
        print("user access")
else:
    print("login required")
print("##################################################################################")
age=22
has_id=True
if age>=20 and has_id:
    print("entry allowed")
else:
    print("access denied")
print("##################################################################################")
allowed_roles=["admin","manager"]
if "admin" in allowed_roles:
    print("authorized")
else:
    print("unauthorized")
print("##################################################################################")
value=None
if value is None:
    print("no value is assigned")
print("##################################################################################")
role="admin"
roles=["admin","user"]
if role in roles:
    print("found")
else:
    print("not found")
print("##################################################################################")
a=[1,2]
b=[1,2]
if a==b:
    print("equal")
if a is b:
    print("same")
else:
    print("diffrerent objects")
print("##################################################################################")
x=5
if x>=0:
    if x>=3:
        print("A")
    else:
        print("B")
else:
    print("C")
print("##################################################################################")
##################################33
age=20
result="adult" if age>=18 else "minor"
print(result)
print("##################################################################################")
for number in range(1,6):
    print(number)
print("##################################################################################")
count=1
while count<=5:
    print(count)
    count+=1
print("##################################################################################")
for i in range(5):
    print(i)
print("##################################################################################")
for i in range(1,19):
    print(i)
print("##################################################################################")
for i in range(2,21,2):
    print(i)
print("##################################################################################")
for i in range(1,21,2):
    print(i)
print("##################################################################################")
for i in range(5,0,-1):
    print(i)
print("##################################################################################")
sum=0
for i in range(1,11):
    sum+=i
print(sum)
print("##################################################################################")
for i in range(1,11):
    print(5*i)
print("##################################################################################")
for i in range(1,6):
    print(i ** 2)
print("##################################################################################")
count=0
for i in range(10):
    count+=1
print(count)
print("##################################################################################")
for i in range(5,5):
    print(i)
print("finished")
print("##################################################################################")
i=1
while i<=5:
    print(i)
    i+=1
print("##################################################################################")
i=5
while i>=1:
    print(i)
    i-=1
print("##################################################################################")
i=0
while i<=10:
    print(i)
    i+=2
print("##################################################################################")
i=1
sum=0
while i<=10:
    sum+=i
    i+=1
print(sum)
print("##################################################################################")
i=1
while i<=10:
    print(i*3)
    i+=1
print("##################################################################################")
i=10
while i>=15:
    print(i)
print("done")
print("##################################################################################")
x=1
while x<=20:
    print(x)
    x*=2
print("##################################################################################")
seconds=3
while seconds >0:
    print(seconds)
    seconds-=1
print("!GO")
print("##################################################################################")
i=1
while i<=3:
    print(i)
    i+=1
else:
    print("completed")
print("##################################################################################")
attempts=0
while attempts<=10:
    attempts +=1
    print("Attempt",attempts)
print("##################################################################################")
i=1
sum=0
while i<=5:
    sum+=i
    i+=1
print(sum)
print("##################################################################################")
i=1
while i<=5:
    print(i*3)
    i+=1
print("##################################################################################")
text="JARVIS"
for ch in text:
    print(ch)
print("##################################################################################")
text="python"
count=0
for ch in text:
    count+=1
print(count)
print("##################################################################################")
text="engineering"
count=0
for ch in text:
    if ch.lower() in "aeiou":
        count+=1
print(count)
print("##################################################################################")
text="python"
count=0
for ch in text:
    if ch.isalpha() and ch.lower() not in "aeiou":
        count+=1
print(count)
print("##################################################################################")
text="python"
result=""
for ch in text:
    result=ch+result
print(result)
print("##################################################################################")
text="ai engineering"
count=0
for ch in text:
    if ch==" ":
        count+=1
print(count)
print("##################################################################################")
text="jarvis engineering"
for ch in text:
    print(ch.upper())
print("##################################################################################")
text="python"
for i in range(len(text)):
    print(i,text[i])
print("##################################################################################")
text="AI2026"
for ch in text:
    if ch.isdigit():
        print(ch,end="")
print("##################################################################################")
text="jaaRVISengineeRING"
count=0
for ch in text:
    if ch.isupper():
        count+=1
print(count)
print("##################################################################################")
numbers=[10,20,30,40,50]
for i in numbers:
    print(i,  end=" ")
print("##################################################################################")
numbers=[10,20,30,40,50,60]
sum=0
for i in numbers:
    sum+=i
print(sum)
print("##################################################################################")
numbers=[10,20,30,40,50]
largest=numbers[0]
for i in numbers:
    if i>largest:
        largest=i
print(largest)
print("##################################################################################")
numbers=[10,5,20,40,50,60,70,89,38,57]
count=0
for i in numbers:
    if i%2==0:
        count+=1
print(count)
print("##################################################################################")
numbers=[10,20,30,40]
squares=[]
for i in numbers:
    squares.append(i**2)
print(squares)
print("##################################################################################")
names=["sameer","arsha","basha","pandu"]
for name in names:
    if name=="sameer":
        print(name)
print("##################################################################################")
numbers=[10,-20,30,-40,50,-60,70,-80,90]
positive=[]
for i in numbers:
    if i>=0:
        positive.append(i)
print(positive)
#########################################
names=["sameer","arsha","basha","pandu"]
for index,name in enumerate(names):
    print(index,name)
####################################
names=["john","paulwalter","tombontom"]
for index,name in enumerate(names):
    print(index,name)
print("##################################################################################")
names=["sofidevine","bethmooney","gorgiawall",]
for index,name in enumerate(names):
    print(index,name)
names=["sofidevine","bethmooney","gorgiawall",]
names=["john","sameer"]
scores=[90,100]
for name,score in zip(names,scores):
    print(name,score)
#################################################
names=["arsha","basha"]
scores=[60,30]
for name,score in zip(names,scores):
    print(name,score)
###########################################333
names=["sofidevine","bethmooney","gorgiawall",]
for index,name in enumerate(names):
    print(index,name)
################################################################################333
names=["sameer","pandu"]
for index,name in enumerate(names):
    print(index,name)
###############################################
names=["pollard","maxwell","viratkohli"," hardikpandya"]
scores=[0,50,100,35]
for name,score in zip(names,scores):
    print(name,score)
print("##################################################################################")
text=["python"]
for i in range(len(text)):
    print(i, text[i])
print("##################################################################################")
text="abcd2456788abnhd"
for ch in text:
    if ch.isdigit():
        print(ch,end=" ")
print("##################################################################################")
numbers=[1,3,4,5,6,7,8]
squares=[]
for i in numbers:
    squares.append(i**2)
print(squares)
print("##################################################################################")
numbers=[1,-2,-3,4,5,-6]
positive=[]
for i in numbers:
    if i>0:
        positive.append(i)
print(positive)
print("##################################################################################")
numbers=[1,2,3,4]
for i in numbers:
    if i==3:
        numbers.remove(i)
print(numbers)
print("##################################################################################")
numbers=[1,3,4,5,6,7,8]
for i in numbers:
    if i==3 or i==5 or i==8 or i==1:
        numbers.remove(i)
print(numbers)
print("##################################################################################")
# TUPLES ITERATING
values=("apple","banana","mango","pineapple")
for value in values:
    print(value,end=" ")
print("##################################################################################")
values=(10,20,30,40,50,60)
sum=0
for value in values:
    sum+=value
    print(sum)
print("##################################################################################")
data=("sameer",21,8.5,True)
for item in data:
    print(item,type(item))
###############################################
data=["sameer",21,19.5,True]
for item in data:
    print(item,type(item))
print("##################################################################################")
colors=["red","green","yellow","pink","white","black"]
for item in range(len(colors)):
    print(item,colors[item])
print("##################################################################################")
companies=["google","meta","amazon","walmart","tcs","infosys","capgemini"]
for item in range(len(companies)):
    print(item,companies[item])
print("##################################################################################")
employees=("sameer",60000),("john",70000)
for name,salary in employees:
    print(name,salary)
print("##################################################################################")
numbers=[10,20,30,40,50]
for i in numbers:
    if i==30:
        print("found")
print("##################################################################################")
values=(10,20,30,40,50,60)
for value in reversed(values):
    print(value,end=" ")
# ITERSTING IN DICTIONARIES
print("##################################################################################")
student={"name":"sameer","age":21,"section":"aiml","percentage":72}
for key in student:
    print(key)
print("##################################################################################")
student={"name":"sameer","age":21,"section":"aiml","percentage":72}
for value in student.values():
    print(value)
print("##################################################################################")
student={"name":"sameer","age":21,"section":"aiml","percentage":72}
for key,value in student.items():
    print(key,value)
print("##################################################################################")
prices={"books":600,"pens":200,"covers":150,"plank":50}
sum=0
for i in prices.values():
    sum+=i
print(sum)
print("##################################################################################")
prices={"books":600,"pens":200,"covers":150,"plank":50}
sum=0
for i in prices.values():
    sum+=i
print(sum)
print("##################################################################################")
scores={"sameer":80,"prashanth":75,"rohan":85,"akshaya":90}
largest=None
top_student=None
for name,score in scores.items():
    if largest is None or score > largest:
        largest=score
        top_student=name
print(top_student,largest)
print("##################################################################################")
scores={"sameer":80,"prashanth":75,"rohan":85,"akshaya":90}
largest=None
top_student=None
for name,score in scores.items():
    if largest is None or score>largest:
        largest=score
        top_student=name
print(top_student,largest)
print("##################################################################################")
scores={"sameer":80,"prashanth":75,"rohan":85,"akshaya":90}
for name,score in scores.items():
    if score>50:
        print(name,score)
print("##################################################################################")
scores={"sameer":80,"prashanth":75,"rohan":85,"akshaya":90}
count=0
for key in scores:
    count+=1
    print(count,end=" ")
print("##################################################################################")
scores={"sameer":80,"prashanth":75,"rohan":85,"akshaya":90}
squares={}
for key,value in scores.items():
    squares[key]=value**2
print(squares)
print("##################################################################################")
scores={"sameer":80,"prashanth":75,"rohan":85,"akshaya":90}
squares={}
for key,value in scores.items():
    squares[key]=value**3
print(squares)
print("##################################################################################")
# NESTED DICTIONARIES
employees={"emp1": {"sameer":70000,"john":60000},"emp2":{"pandu":40000,"arsha":30000}}
for employee_id,details in employees.items():
    print(employee_id)
    for key,value in details.items():
        print(key,value)
print("##################################################################################")
employees={"emp1":{"sameer":600000,"pandu":700000},"emp2":{"prashanth":3000000,"rohan":5000000}}
for employee_id,details in employees.items():
    print(employee_id)
    for key,value in details.items():
        print(key,value)
print("##################################################################################")
usage={"sameer":100,"prashanth":500,"arsha":250,"pandu":10000,"basha":200,"john":1500000}
for name,tokens in usage.items():
    if tokens>500:
        print(name,"high usage")
    else:
        print(name,"low usage")
print("##################################################################################")
usage={"sameer":100,"prashanth":500,"arsha":250,"pandu":10000,"basha":200,"john":1500000}
for name,tokens in usage.items():
    if tokens>5000:
        print(name,"high usage")
    else:
        print(name,"low usage")
print("##################################################################################")
scores={"sameer":500,"pandu":700}
for name in scores:
    scores["sameer"]=10000
print(scores)
print("##################################################################################")
scores={"sameer":500,"pandu":700}
for key in scores:
    print(key,scores[key])
print("##################################################################################")
# SET ITERATIONS
values={10,20,30,40,50}
for value in values:
    print(value,end="  ")
print("##################################################################################")
numbers={10,20,30,20,10,40,90,100,400,4,90}
unique=set()
for i in numbers:
    unique.add(i)
print(unique)
print("##################################################################################")
numbers={10,20,30,20,10,40,90,100,400,4,90}
unique=set()
for i in numbers:
    unique.add(i)
print(unique)
print("##################################################################################")
roles={"admin","owner","manager","user"}
for role in roles:
    if role=="manager":
        print(role)
print("##################################################################################")
items={"apple","banana","mango","paapaya","redavakai"}
unique=set()
for item in items:
    unique.add(item)
print(len(unique))
print("##################################################################################")
numbers={"a":1,"b":2,"c":3}
squares={}
for key,value in numbers.items():
    squares[key]=value**2
print(squares)
print("##################################################################################")
employees={"emp1":{"sameer":21,"zahera":32},"emp2":{"pandu":21,"rascal":32}}
for employee_id,details in employees.items():
    print(employee_id)
    for key,value in details.items():
        print(key,value)
print("##################################################################################")
text="banana"
for ch in set(text):
    print(ch)
print("##################################################################################")
numbers=[10,20,30]
iterator=iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print("##################################################################################")
numbers=[10]
iterator=iter(numbers)
print(next(iterator))
try:
    print(next(iterator))
except StopIteration:
    print("no more elements")
print("##################################################################################")
names=["sameer","zahera","arsha","pandu"]
ages=[21,22,30,26]
roles=["ai engineer","doctor","housewife","housewife"]
for name,age,role in zip(names,ages,roles):
    print(name,age,role)
print("#################################################################################")

for i in range(1,10):
    for j in range(1,5):
        print(i,j)
print("##################################################################################")
for i in range(10):
    for j in range(10):
        print("*",end=" ")
    print()
print("##################################################################################")
for i in range(1,10):
    for j in range(i):
        print("$",end=" ")
    print()
print("##################################################################################")
for i in range(1,6):
    for j in range(1,5):
        print(i*j,end=" ")
    print()
print("##################################################################################")
list_a=[10,20,30700,50]
list_b=[10,20,30,40,50]
for a in list_a:
    for b in list_b:
        if a==b:
            print(a,end=" ")
else:
        print("different")
print("##################################################################################")
for i in range(1,4):
    for j in range(1,4):
        if j==2:
            break
        print(i,j)
print("##################################################################################")
for i in range(1,4):
    for j in range(1,4):
        if j==2:
            continue
        print(i,j)
print("##################################################################################")
i=1
while i<=3:
    j=1
    while j<=2:
        print(i,j)
        j+=1
    i+=1
print("##################################################################################")
for i in range(1,3):
    for j in range(1,3):
        for k in range(1,3):
            print(i,j,k)
print("##################################################################################")
departments=["cloud","AI"]
employees=["sameer","rahul"]
for department in departments:
    for employee in employees:
        print(employee,"works in", department)
print("##################################################################################")
for i in range(1,4):
    for j in range(1,4):
        if i==j:
            pass
        print(i,j)
print("##################################################################################")
for i in range(1,6):
    if i==5:
        break
    print(i)
print("##################################################################################")
for i in range(1,10):
    if i==5 or i==7:
        continue
    print(i)
print("##################################################################################")
i=1
while i<=4:
    if i==3:
        break
    print(i)
    i+=1
print("##################################################################################")
i=1
while i<=10:
    if i==5:
        break
    print(i)
    i+=1
print("##################################################################################")
for i in range(1,4):
    print(i)
else:
    print("loop completed")
print("##################################################################################")
for i in range(1,5):
    if i==3:
        continue
    print(i)
else:
    print("loop finished")
print("##################################################################################")
numbers=[10,20,30,40,50,60]
target=100
for number in numbers:
    if number==target:
        print("target finished")
        break
else:
    print("target not found")
print("##################################################################################")
for i in range(5):
    i=i+10
    print(i)
print("##################################################################################")
for i in range(20):
    print(i)
    print("final:",i)
print("##################################################################################")
for i in range(0):
    print(i)
print(i)
print("##################################################################################")
for i in range(1,6):
    if i%2==0:
        continue
    print(i)
print("##################################################################################")
for i in range(1,9):
    if i==3:
        continue
    if i==6:
        break
    print(i)
print("##################################################################################")
sum=0
for i in range(1,8):
    sum+=i
print(sum)
print("##################################################################################")
words="JARVIS"
for word in words:
    if word=="A":
        continue
    print(word)
print("##################################################################################")
numbers=[1,2,3,4,5,6,7,8,9,10]
for number in numbers:
    if number % 2==0:
        continue
    print(number)
print("##################################################################################")
numbers=[1,2,3,4,5,6,7,8,9,10]
numbers=[number for number in numbers if number %2!=0]
print(numbers)
print("##################################################################################")
for i in range(1,6):
    for j in range(1,4):
        if j==2:
            break
        print(i,j)
print("##################################################################################")
employee={"name":"sameer","role":"AI ENGINEER"}
for key,value in employee.items():
    print(key,value)
print("##################################################################################")
matrix=[[1,2],[1,3],[1,4],[1,5],[1,6]]
for i in matrix:
    for value in i:
        print(value,end=" ")
print("##################################################################################")
i=1
while i<=3:
    print(i)
    i+=1
else:
    print("finished")
print("##################################################################################")
i=1
while i<=5:
    if i==4:
        break
    print(i)
    i+=1
else:
    print("loop completed")