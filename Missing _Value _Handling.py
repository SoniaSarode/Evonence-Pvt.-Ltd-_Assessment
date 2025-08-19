import pandas as pd


data = {
    "name": ["Ajay", "Vijay", "Sujay", "Ram", "Shyam"],
    "income": [50000, None, 60000, None, 120000]
}
df = pd.DataFrame(data)

skewness = df["income"].dropna().skew()

if abs(skewness) <= 0.5:  
    median_value = df["income"].median()
    df["income"].fillna(median_value, inplace=True)
    print("Filled missing values with median:", median_value)
else:  
    mode_value = df["income"].mode()[0]
    df["income"].fillna(mode_value, inplace=True)
    print("Filled missing values with mode:", mode_value)

print(df)
