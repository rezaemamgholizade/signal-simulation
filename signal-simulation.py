import numpy as np
import pandas as pd
#time frame
a = np.linspace(0,2*np.pi,100)
#Definition of waves
y1 = np.sin(a)
y2 = np.cos(a)
y3 = y1+y2
#round
y1 = np.round(y1, 3)
y2 = np.round(y2, 3)
y3 = np.round(y3, 3)
#save csv
data = {"a": a, "sin(a)": y1, "cos(2a)": y2, "combined": y3}
df = pd.DataFrame(data)
df.to_csv("waves.csv", index=False)