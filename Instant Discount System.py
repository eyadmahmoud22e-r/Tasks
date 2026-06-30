print(" welcome ")

originValue = int(input(" enter purchase value "))

if originValue >= 500:
    print(" you have discount 20% ")
    discount = originValue * 0.2
    totalValue = originValue - discount
    print(f" the total value after the discount = {totalValue:,} ")

elif originValue >= 100 and originValue < 500:
    print(" you have discount 10% ")
    discount = originValue * 0.1
    totalValue = originValue - discount
    print(f" the total value after the discount = {totalValue:,} ")

else:
    print(" you have No discount ")
    print(f" the total value = {originValue:,} ")