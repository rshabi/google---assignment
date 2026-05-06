# Google Company Data Analysis Assignment

## Student Information
- Name: Sohaib  
- SAP ID: 80396  
- Subject: Design and Analysis of Algorithms  
- Instructor: Sir Krar Haider  

## Project Overview
This project analyzes Google stock data using Python.

## Tools Used
- Python
- Pandas
- Matplotlib
- Google Colab

## Code
```python
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('dataset.csv')
print(data.head())
print(data.describe())

plt.plot(data['Close'])
plt.title("Google Stock Closing Prices")
plt.show()
```

## Conclusion
Basic data analysis is performed efficiently using simple algorithms.
