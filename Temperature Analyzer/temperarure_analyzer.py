import numpy as np

temperatures = [[28,30,32,31,27,25,26],
                [35,37,33,21,38,32,39],
                [21,29,27,35,31,28,38]
        ]
print(temperatures)
print("hottest temperature: ", np.max(temperatures))
print("coldest tempreature: ",np.min(temperatures))
print("Average temperature of each day: ",np.mean(temperatures, axis=0))
print("temperature of first 3days of each city: ", np.array(temperatures)[:,:3])
