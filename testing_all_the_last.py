# my_name = "Zulqarnain"
# my_age = 19
# city= "Bhakkar"

# print(f"my name is{my_name}.\nmy age is {my_age}\nI live in {city}")

# #====================2==============

# number = int(input("number do:"))
# if number<0:
#     print("bhai number negative hai")
# elif number>0:
#     print("bhai number positive hai")
# else:
#     print("bhai number zero hai")

# #============================

# marks = int(input("Bhai apne marks btao(1 to 100):"))
# if marks>=101:
#     print("bhai shii number do")
# elif marks>=80:
#     print("your grade is A")
# elif marks>=60:
#     print("Your grade is B")
# elif marks>=40:
#     print("Grade is C")

# elif marks >= 1:
#     print("bhai ap fail ho")
# else:
#     print("bhai shhi number do.")

# #===============================

# for i in range(1, 21): #'''q kh apne khha kh 20 tak do,toh 20 bhi i think shamil hai, agr shamil ni toh iss line ko for i in range(1,20): ker lo'''
#     if i%2==0:
#         print(i)

# #================================
# tab= int(input("bhai number do:"))
# nem= 10

# for i in range(1,nem+1):# ya phir nem ke variable ko 11 ker do q kh last included ni hota
#     print(f"{tab}x{i}={tab*i}")

# #======== 1 se 5 tak ka total nikaloo ??? ye kasa swal hai ; swal smg ni aaii

dic= []
for i in range(5):
    num = int(input("Num="))
    dic.append(num)

bra = dic[0]
for i in dic:
    if i>bra:
        bra = i
print(f"bra={bra}")
chota = dic[0]
for i in dic:
    if chota>i:
        chota=i
print(f"chota={chota}")

total = 0
for i in dic:
    total = total + i

print(f"total is {total}")

avg = ((total/2)/2)
print(f"average is {avg}")


