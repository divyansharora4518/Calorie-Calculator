#calorie reader


print("welcome")
name=str(input("enter your name:"))
gender=str(input("enter your gender:"))
age=int(input("enter your age:"))
height=float(input("enter your height(in m):"))
weight=int(input("enter your weight(in kg):"))


#bmi calculator


bmi=weight/(height*height)
print("bmi:",bmi)
if gender==("male"):
    bmr=(10*weight)+(6.25*height*100)-(5*age)+(5)
    print("bmr:",bmr)

elif gender==("female"):
    bmr=(10*weight)+(6.25*height*100)-(5*age)-(161)
    print("bmr:",bmr)

    
#tdee calculator


print("""
1=[littile to no excercise]
2=[light excercise/sports1-3 day/week]
3=[moderate excercise/sports3-5 day/week]
4=[hard excercise/sports6-7 day/week]
5=[very hard excercise/sports and a physical job]""")


#activity multiplier


i=int(input("enter now:"))
if i==1:
    tdee=bmr*1.2

elif i==2:
    tdee=bmr*1.375

elif i==3:
    tdee=bmr*1.55

elif i==4:
    tdee=bmr*1.72

elif i==5:
    tdee=bmr*1.9

print("tdee:",tdee)

food={"poha":260,
"jalebi":100,
"gulabjamun":175,	
"brad bada":200,	
"samosa":220,	
"kachori":175,	
"vada pav":300,	
"burger":350,	
"veg biryani":450,
"curd":225,
"cutlet":108,
"dalbada":90,
"paneer":90,
"pasta":250,
"noodels":250,
"kadhipakode":350,
"dal":175,
"cholee":150,
"daal makhni":350,
"aloosabji":100,
"idli":60,
"menduvada":125,
"kukumbar":8,
"gajar":21,
"dosa":150,
"masala Dosa":350,
"vada":100,
"poha":250,
"upma":200,
"paratha":200,
"aloo Paratha":250,
"roti":100,
"Cooked Rice":225,
"Chicken Curry":350,
"palak Paneer":280,
"rajma Chawal":450,
"dhokla":60,
"pani Puri/Golgappa":100,
"rasgulla":120}

cal=0
item=str (input("enter your item:"))
d=float(input("enter the number or quantity:"))
cal=(cal+food[item])*d
while True:
    
    a=input("want to add another item ? ")
    if a=="no":
        break
    elif a=="yes":
        i=input("enter item :")
        x=float(input("enter the number or quantity:"))
        if i in food :
            cal=(cal+food[i])*d
        else :
            f=int(input("the calorie of the item:"))
            cal=(cal+f)*d
            l={i:f}
            food.update(l)
            continue
    else:
        print("retry !")
        continue
print("cal:",cal)
print(food)
if cal>tdee:
    g=(cal-tdee)*7.7
    print("weight gain in gm:",g)
    print("good luck for next time")
elif cal==tdee:
    print("no loose no gain")
    print("keep it up")
elif cal<tdee:
    l=(tdee-cal)*7.7
    print("weight loose in gm:",l)
    print("very good ")


#calculation for reqired protien

p=(weight*1.0)
print("you shoul have eat protine(in gm):",p)


#calculation of bsa(vasa)

import math
bsa=math.sqrt((height*100*weight)/3600)
print("bsa:",bsa)

#calculation for carbohydrates
print("""
1=[littile to no excercise]
2=[light excercise/sports1-3 day/week]
3=[moderate excercise/sports3-5 day/week]
4=[hard excercise/sports6-7 day/week]
5=[very hard excercise/sports and a physical job]""")

a=int(input("enter now:"))
if a==1:
    c=weight*4

elif a==2:
    c=weight*6

elif a==3:
    c=weight*8

elif a==4:
    c=weight*10

elif a==5:
    c=weight*11
print("carbohydrates:",c)

#calculation for required water
w=30*weight+500
print("required water in ml:",w)
