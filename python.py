import random from random

c=['حجرة ، ورقة مقص']
cr=random.choice(c)
person=input("ادخل حجرة ورقة مقص")
win=(person=="حجرة" and cr=="مقص")or/
(person=="ورقة" and cr=="حجرة")or/
(person=="مقص" and cr=="ورقة")
if person==cr:
    print("تعادل")
elif person==win:
    print("لقد فزت")
else:
    print("لقد خسرت")