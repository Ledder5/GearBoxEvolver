import matplotlib.pyplot as plt
import numpy as np
from numpy import random
#x = np.arange(0,100)
#print(x)

targetRatio = 0.5

maxFlips = 1000

def bestBet():
    bestBet = 0
    bestBetVal = 0
    flips = random.choice([0, 1], size=(maxFlips))
    sum = 0
    for i in np.arange(1,maxFlips):
        
        sum = sum + flips[i]
        #print(sum)
        flipRatio = sum/i
        
        if abs(targetRatio-bestBetVal) >= abs(targetRatio-flipRatio):
            # new best
            #print("new best")
            #print(flipRatio)
            #print("Num flips =")
            #print(i)
            bestBetVal = flipRatio
            bestBet = i

    return bestBet


bestBets = np.zeros(maxFlips)   

sampleSize = 10000
for i in  np.arange(0,sampleSize):
    #print("person no =")
    if i % 100  == 0:
        print(i)
    # print(i)
    bestBetNo = bestBet()
    # print("best bet =")
    # print(bestBetNo)
    bestBets[bestBetNo] += 1
    #print(bestBet())

plt.plot((bestBets/sampleSize)*100)
plt.show()