i =1

while i <= 9:
    if i not in [2,4,8]:
        print(i)
    i += 1
print("-----------------------------")
number1 = 0

while number1 <=10:
    number1 +=1
    if number1 % 2 ==0:
        continue
    print(number1)