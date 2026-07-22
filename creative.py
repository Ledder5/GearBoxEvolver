import matplotlib.pyplot as plt
import numpy as np

"""
rng = np.random.default_rng()
mutations = np.round(rng.normal(0,1,[100,3]))
print(mutations)

values = np.arange(np.min(mutations), np.max(mutations)+1)

occurences = np.empty([0])
for val in values:
    count = mutations.size - np.count_nonzero(mutations-val)
    occurences = np.append(occurences, count)

plt.bar(values, occurences)
plt.show()"
"""

# print(np.ones([3 + 1,1]))

rng = np.random.default_rng()
mutations = rng.normal(0,5,[1000])

sortedMutations = np.sort(mutations)
closenes = sortedMutations

for i in np.arange(0, closenes.size) :
    
    if i == 0:
        closenes[i] = sortedMutations[i+1]-sortedMutations[i]
        continue
    
    if i == closenes.size-1:
        closenes[i] = sortedMutations[i]-sortedMutations[i-1]
        continue

    a = sortedMutations[i+1]-sortedMutations[i]
    b = sortedMutations[i]-sortedMutations[i-1]
    closenes[i] = np.abs((a+b)/2)

counts, bins = np.histogram(mutations)
plt.stairs(counts, bins)
plt.plot(closenes*20)
plt.show()
