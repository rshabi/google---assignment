import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('dataset.csv')

print("First 5 rows:")
print(data.head())

print("\nStatistics:")
print(data.describe())

plt.plot(data['Close'])
plt.title("Google Stock Analysis")
plt.show()
