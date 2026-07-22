import matplotlib.pyplot as plt
import numpy as np
import time

minGearSize = 8
maxGearSize = 40

# check for all irreducable fractions with denominbastors up to maxGearSize
def isReducable(numerator, denominator):
    rem = numerator
    denominatorIn = denominator
    while rem > 0:
        prevRem=rem
        rem = denominator % rem
        denominator = prevRem
    if prevRem > 1:
        # print("Is reducable to:")
        # print(int(numerator/prevRem), "/",  int(denominatorIn/prevRem))
        return 1
    else:
        # print("Not reduacable")
        return 0


posRatios = np.array([[1, 1]])
"""
posRatios = np.append(posRatios, [[1, 2]], axis = 0)
posRatios = np.append(posRatios, [[1, 3]], axis = 0)
posRatios = np.append(posRatios, [[2, 3]], axis = 0)
print(posRatios)
print(posRatios[2, 0]) # rationNum, numer/denom
# isIrreducable(10, 20)
"""
minRatio = minGearSize/maxGearSize

for denom in np.arange(2,maxGearSize+1):

    for numer in np.arange(1,denom):

        if (numer/denom) < minRatio: # Ratio too small
            continue

        if isReducable(numer, denom): # Ratio is reducable
            continue
        
        posRatios = np.append(posRatios, [[numer, denom]], axis = 0) # Add to list


# posRatios = np.append(np.flip(posRatios, 0), np.flip(posRatios, 1), axis = 0)
posDeci = posRatios[:,0]/posRatios[:,1]
sortKey = np.argsort(posDeci)
sortedRatios = np.empty([0,2])
for i in np.arange(0, posRatios[:,0].size):
    sortedRatios = np.append(sortedRatios, [posRatios[sortKey[i],:]], axis = 0)
    
sortedRatios = np.append(np.flip(sortedRatios, 1), np.flip(sortedRatios, 0), axis = 0)
sortedRatios = np.flip(sortedRatios, 1)
numRatios = sortedRatios[:,0].size
# print(sortedRatios)
# print(posRatios[:,0].size)

rng = np.random.default_rng()

def refRatio2Ratio(refRatio, ratios):
    return ratios[int(refRatio),:]

def refBox2Box(refBox, ratios):
    box = np.empty([0,2])
    for ratioNo in np.arange(0, refBox.size):
        box = np.append(box, [refRatio2Ratio(refBox[ratioNo], ratios)], axis=0)
    return box

def genRandBox(refRatios, numGears):
        box = np.empty([0])
        for gear in np.arange(0, numGears):
            rand = rng.integers(low = 0, high = refRatios.size)
            box = np.append(box, [refRatios[rand]], axis = 0)
        return box

def genRandPop(refRatios, numGears, popSize):
    pop = np.empty([0,numGears])
    for box in np.arange(0, popSize):
        box = genRandBox(refRatios, numGears)
        pop = np.append(pop, [box[:]], axis = 0)
    return pop

def calcBoxRatio(gearIn, gearOut, refBox, ratioList):
    box = refBox2Box(refBox, ratioList)
    combiOuts = gearIn # Ignore shit naming conventions
    for gear in np.arange(0, box[:,0].size):
        combiOuts = combiOuts * box[gear, 0]
    
    combiIns = gearOut
    for gear in np.arange(0, box[:,1].size):
        combiIns = combiIns * box[gear, 1]

    boxRatio = combiOuts/combiIns
    # print("boxRatio")
    # print(boxRatio)
    return boxRatio

def calcBoxStdDev(refBox):
    mean = np.mean(refBox)
    devis = refBox.flatten()
    size = devis.size
    devis = (devis - mean)**2
    sumOfDevi = devis.sum()
    stdDevi = np.sqrt(sumOfDevi/size)
    return stdDevi

def fitCheck(gearIn, gearOut, refBox, logTargetRatio, ratioList):
    # combiOuts = box[:,0]
    ratioWeight = 500
    stdDeviWeight = 1

    boxRatio = calcBoxRatio(gearIn, gearOut, refBox, ratioList)
    boxRatio = np.log(boxRatio)
    ratioDiff = np.abs(boxRatio-logTargetRatio)

    stdDevi = calcBoxStdDev(refBox)

    fitness = ratioDiff*ratioWeight + stdDevi*stdDeviWeight
    return fitness

def findFitestInPop(pop, gearIn, gearOut, logTargetRatio, ratioList):
    logTarget = logTargetRatio

    fitneses = np.empty([0])
    for boxNo in np.arange(0, pop[:,0].size):
        fitnes = fitCheck(gearIn, gearOut, pop[boxNo,:], logTarget, ratioList)
        fitneses = np.append(fitneses, fitnes)

    # popRanking = np.argsort(fitneses)

    fitestPos = np.argmin(fitneses)
    fitestInPop = pop[fitestPos,:]
    # print("Fittest in pop:")
    # print(refBox2Box(pop[fittestPos,:], ratioList))
    # print("Ratio:")
    # print(calcBoxRatio(gearIn, gearOut, pop[fittestPos,:], ratioList))
    # print("Fitness:")
    # print(fitneses[fittestPos])

    averageFitnes = np.mean(fitneses)
    # print("average fitnesses:")
    # print(averageFitnes)

    return fitestInPop


def genNewPop(ratioList, prevPop, gearIn, gearOut, logTargetRatio):
    # numSurvivors = 10
    # heat = 3

    def killTheWeak(pop, gearIn, gearOut, logTargetRatio, ratioList, numSurvivors=10, tournieSize=4):
        """
        logTarget = np.log(targetRatio)

        fitneses = np.empty([0])
        for boxNo in np.arange(0, pop[:,0].size):
            fitnes = fitCheck(gearIn, gearOut, pop[boxNo,:], logTarget, ratioList)
            fitneses = np.append(fitneses, fitnes)
        
        print("Average fitness:")
        print(np.mean(fitneses))

        popRanking = np.argsort(fitneses)

        survivors = np.empty([0,pop[0,:].size])
        for boxNo in np.arange(0, pop[:,0].size):
            if popRanking[boxNo] < numSurvivors:
                survivors = np.append(survivors, [pop[boxNo,:]], axis=0)

                if popRanking[boxNo] == 0:
                    print("Fittest in pop:")
                    print(refBox2Box(pop[boxNo,:], ratioList))
                    # print("Fitness:")
                    print(calcBoxRatio(gearIn, gearOut, pop[boxNo,:], ratioList))
        """
        logTarget = logTargetRatio
        """
        allFitneses = np.empty([0])
        for boxNo in np.arange(0, pop[:,0].size):
            fitnes = fitCheck(gearIn, gearOut, pop[boxNo,:], logTarget, ratioList)
            allFitneses = np.append(allFitneses, fitnes)
        
        print("Average fitness:")
        print(np.mean(allFitneses))
        """
        survivors = np.empty([0,pop[0,:].size])
        for survivor in np.arange(0,numSurvivors):

            isDupe = 1
            while isDupe == 1: # create contenderlist with no dupelicates
                contenders = rng.integers(low = 0, high = pop[:,0].size, size=[tournieSize])
                # check for duplicates
                isDupe = 0
                for a in np.arange(0,pop[0,:].size):
                    for b in np.arange(0,pop[0,:].size):
                        if a == b:
                            continue
                        if contenders[a]==contenders[b]: # There is a dupe
                            isDupe = 1
                            break
                    if isDupe == 1:
                        break
            
            fitneses = np.empty([0])
            for contender in contenders:
                fitnes = fitCheck(gearIn, gearOut, pop[contender,:], logTarget, ratioList)
                fitneses = np.append(fitneses, fitnes) 
            
            bestContenderNum = contenders[np.argmin(fitneses)]
            survivors = np.append(survivors, [pop[bestContenderNum,:]], axis=0)

        return survivors
    
    def makeBabies(parents, numChildren):
        # genePool = parents.flatten()
        # children = genRandPop(genePool, parents[0,:].size, numChildren)
        numGears = parents[0,:].size
        babies = np.empty([0,numGears])
        for babyNo in np.arange(0, numChildren):
            baby = np.empty([0])

            for gearNo in np.arange(0, numGears):
                parentNo = rng.integers(low = 0, high = numGears)
                refRatio = parents[parentNo,gearNo]
                baby = np.append(baby, refRatio)
            
            babies = np.append(babies, [baby], axis=0)

        return babies
    
    def mutateBabies(babies, maxRatioRef, heat=1):
        mutations = np.round(rng.normal(0,heat,[babies[:,0].size,babies[0,:].size]))
        mutatedBabies = babies+mutations
        mutatedBabies = np.where(mutatedBabies < 0, 0, mutatedBabies) # if a refRatio is less than zero set it to zero
        mutatedBabies = np.where(mutatedBabies >= maxRatioRef, maxRatioRef-1, mutatedBabies)
        return mutatedBabies
    
    culledPop = killTheWeak(prevPop, gearIn, gearOut, logTargetRatio, ratioList)
    # plotPop(culledPop, ratioList, gearIn, gearOut)
    newPop = makeBabies(culledPop, prevPop[:,0].size)
    newPop = mutateBabies(newPop, ratioList[:,0].size)
    
    return newPop


numGears = 3
g0 = 12
gO = 60

popSize = 1000
targetRatio = 3/4
logTargetRatio = np.log(targetRatio)

oldPop = genRandPop(np.arange(0, numRatios), numGears, popSize)
# print("Start pop:")
# print(oldPop)

bestRefBox = oldPop[0,:]
bestBoxFitnes = 10000

fitnesOverTime = np.empty([0])

plt.ion()
# creating subplot and figure
fig, ax = plt.subplots()
lines = [ax.plot(range(numGears+2), np.zeros(numGears+2), label=f'Line {i+1}')[0] for i in range(10)]
 
# setting labels
ax.set_xlabel('Axel')
ax.set_ylabel('Normalised angular velocity')
ax.set_title('Gear box parents')
ax.legend()
ax.set_ylim(0, 10)  # Set y-axis limits

def plotPop(pop, ratioList, g0, gO):
    normalisedGearOut = (g0+gO)/2
    popAxelSpeeds = np.ones([pop[:,0].size,pop[0,:].size+2])
    for box in np.arange(0, pop[:,0].size):
        for axel in np.arange(1, pop[0,:].size+2):
            if axel == pop[0,:].size+1:
                gearIn = gO
            else:
                gearIn = ratioList[int(pop[box, axel-1]), 1]
                gearInTwin = ratioList[int(pop[box, axel-1]), 0]
                gearIn = (normalisedGearOut/gearInTwin) * gearIn
            """
            if axel == 1:
                gearOut = g0
            else:
                gearOut = ratioList[int(pop[box, axel-2]), 0]
            """
            # gearIn = (normalisedGearOut/gearOut) * gearIn
            if axel == 1:
                axelSpeed = popAxelSpeeds[box,axel-1] * (g0/gearIn)
            else:
                axelSpeed = popAxelSpeeds[box,axel-1] * (normalisedGearOut/gearIn)
            popAxelSpeeds[box,axel] = axelSpeed

    for i, line in enumerate(lines):
        line.set_ydata(popAxelSpeeds[i,:])  # Update the y-data for each line
    fig.canvas.draw()  # Redraw the figure
    fig.canvas.flush_events()  # Flush the GUI events
    # time.sleep(0.1)
    pass

for gen in np.arange(0,300):
    if gen == 0 :
        newPop = genNewPop(sortedRatios, oldPop, g0, gO, logTargetRatio)
    else:
        newPop = genNewPop(sortedRatios, newPop, g0, gO, logTargetRatio)

    fitestRefBoxInPop = findFitestInPop(newPop, g0, gO, logTargetRatio, sortedRatios)
    fitestfitnesInPop = fitCheck(g0, gO, fitestRefBoxInPop, logTargetRatio, sortedRatios)
    fitnesOverTime = np.append(fitnesOverTime, fitestfitnesInPop)
    if fitestfitnesInPop < bestBoxFitnes:
        bestRefBox = fitestRefBoxInPop
    
    if gen % 10 == 0:
        plotPop(newPop, sortedRatios, g0, gO)


print("Best box found:")
print(refBox2Box(bestRefBox, sortedRatios))
print("Box ratio:")
print(calcBoxRatio(g0, gO, bestRefBox, sortedRatios))
print("Box fitness:")
print(fitCheck(g0, gO, bestRefBox, logTargetRatio, sortedRatios))

# plt.plot(fitnesOverTime)

# print("Final Pop:")
# print(newPop)

plotPop(newPop, sortedRatios, g0, gO)
plt.ioff()
plt.show()
plt.plot(fitnesOverTime)
plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.title("Fitness over time")
plt.show()
