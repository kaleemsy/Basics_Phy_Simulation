 # A Semiconductor Diodes real Experimental IV-data, read from .txt file and then plotted using the matplotlib

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Read data from .txt file

df = pd.read_csv("ivdata.txt", sep="\t", 
                 usecols=[0,1], skiprows=1, header= None)


# Convert columns into Numpy arrays

v = df.iloc[:,1].to_numpy()     # voltage is in 2nd column of txt file
i = df. iloc[:,0].to_numpy()    # current is in 1st column of txt file

# Plot IV curve using the matplotlib functions

plt.figure(figsize=(8,5))
plt.scatter(v, i, marker='o', label="Experimental")
plt.xlabel("voltage (V)")
plt.ylabel("current (A)")
plt.legend()
plt.grid(alpha=0.4)
plt.savefig("data/IV_curve.png", dpi=300, bbox_inches="tight")
plt.show()


