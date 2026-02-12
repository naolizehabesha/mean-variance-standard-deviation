import pandas as pd
import numpy as np

def calculate(baa):
    if len(baa) != 9:
        raise ValueError("List must contain nine numbers.")
    else:
        arrayy = np.array(baa)
        arrayy = arrayy.reshape(3,3)
        
        mean1 = np.mean(arrayy, axis= 0).tolist()
        mean2 = np.mean(arrayy, axis = 1).tolist()
        mean3 = np.mean(arrayy, axis = None)
        mean = [mean1, mean2, mean3]

        var1 = np.var(arrayy, axis= 0).tolist()
        var2 = np.var(arrayy, axis= 1).tolist()
        var3 = np.var(arrayy, axis= None)
        variance = [var1, var2, var3]

        std1 = np.std(arrayy, axis= 0).tolist()
        std2 = np.std(arrayy, axis= 1).tolist()
        std3 = np.std(arrayy, axis= None)
        standard_deviation = [std1, std2, std3]


        max1 = np.max(arrayy, axis= 0).tolist()
        max2 = np.max(arrayy, axis= 1).tolist()
        max3 = np.max(arrayy, axis= None)
        max = [max1, max2, max3]

        min1= np.min(arrayy, axis= 0).tolist()
        min2= np.min(arrayy, axis= 1).tolist()
        min3= np.min(arrayy, axis= None)
        min = [min1, min2, min3]

        sum1 = np.sum(arrayy, axis= 0).tolist()
        sum2 = np.sum(arrayy, axis= 1).tolist()
        sum3 = np.sum(arrayy, axis= None)
        sum = [sum1, sum2, sum3]
    return {
       'mean': mean,
       'variance': variance,
       'standard deviation': standard_deviation,
       'max': max,
       'min': min,
       'sum': sum

    }
