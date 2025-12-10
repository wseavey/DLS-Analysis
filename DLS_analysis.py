import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#filepath goes here \/ \/ \/
file_path = r"C:\Users\Public\Documents\Malvern Instruments\Zetasizer\Export Data\bsacorrelation.csv"
#                   /\ /\ /\

#read in as dataframe
df = pd.read_csv(file_path, encoding='unicode_escape')

#reference the only column that has any data smh
corrdata = df['Correlation Data[1]']

#create time axis
corrtimes = np.arange(0,192, 1)
# corrdelay = df['Correlation Delay Times[1] (µs)']

#split data into
corrdata = [float(x) for x in corrdata[7].split(',')]
# corrdelay.str.split(',', expand=True)


#plotting
print(corrdata)
plt.xscale('log')
plt.plot(corrtimes,corrdata)
plt.show()

# df2 = pd.DataFrame(df['Correlation Data[1]'])
# df2.plot()

# plt.show()