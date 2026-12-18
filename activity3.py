#using not in and in opperators
science=90
math=89
english=60

total=science+math+english
avg=total/3
print("avrage",avg)
if avg>91 and avg<100:
    print("you have an A grade")
elif avg in range (81,91):
    print("you have a B grade")
else:
    print("you have c,d or f grade")
 