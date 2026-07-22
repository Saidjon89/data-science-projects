import pandas as pd

df = pd.read_csv("world-happiness-report-2019.csv")

print(df.head())
print(df.shape)
print(df.columns)
# 1. Eng baxtli 5 ta davlat
print(df.nsmallest(5, 'Ladder')[['Country (region)', 'Ladder']])

# 2. Eng kam baxtli 5 ta davlat
print(df.nlargest(5, 'Ladder')[['Country (region)', 'Ladder']])

# 3. O'zbekiston qayerda?
print(df[df['Country (region)'] == 'Uzbekistan'])
import matplotlib.pyplot as plt

# Eng baxtli 10 ta davlat
top10 = df.nsmallest(10, 'Ladder')

plt.figure(figsize=(10, 6))
plt.barh(top10['Country (region)'], top10['Ladder'])
plt.title("Eng baxtli 10 ta davlat")
plt.xlabel("Reyting")
plt.gca().invert_yaxis()
plt.show()
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.scatter(df['Log of GDP\nper capita'], df['Ladder'])
plt.title("GDP va Baxtlilik bog'liqligi")
plt.xlabel("GDP")
plt.ylabel("Baxtlilik reytingi")
plt.show()