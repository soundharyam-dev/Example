import pandas as pd
# First dataset
df1 = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Arun", "Priya", "Ravi"]
})
# Second dataset
df2 = pd.DataFrame({
    "ID": [2, 3, 4],
    "Salary": [25000, 30000, 35000]
})
# Inner Join
inner = pd.merge(df1, df2, on="ID", how="inner")
print("Inner Join:")
print(inner)
# Left Join
left = pd.merge(df1, df2, on="ID", how="left")
print("\nLeft Join:")
print(left)
# Outer Join
outer = pd.merge(df1, df2, on="ID", how="outer")
print("\nOuter Join:")
print(outer)

