import time
import math
tOne = time.time()
oneSecond = False
fibolist = [1,1]
while oneSecond is False:
    i = len(fibolist)
    fibolist.append(fibolist[i-1]+fibolist[i-2])
    tTwo = time.time()
    timePassed = (tTwo - tOne)
    if timePassed > 1:
        break

print(timePassed)
j = len(fibolist) - 1
digitLength = math.floor(math.log10(fibolist[j])) + 1
print(digitLength)
print(j)