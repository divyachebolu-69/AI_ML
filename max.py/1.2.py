import numpy as np
marks = np.array([[80, 90, 70],
                  [95, 85, 90],
                  [60, 75, 65]])
print(marks.sum(axis=0))      
print(marks.sum(axis=1))      
print(marks.mean(axis=1))    
print(marks.max(axis=0)) 
best = marks.mean(axis=1).argmax()
print("Best student index:", best)
x = np.array([3, 1, 4, 1, 5])
print(np.cumsum(x))      
print(np.median(x), np.percentile(x, 75))