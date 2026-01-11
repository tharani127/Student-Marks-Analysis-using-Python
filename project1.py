import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students_marks.csv")
print(df)

df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)
print(df)

highest = df["Average"].max()
lowest = df["Average"].min()
class_avg = df["Average"].mean()

print("Highest Average:", highest)
print("Lowest Average:", lowest)
print("Class Average:", class_avg)

df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 40 else "Fail")
print(df)

top_3 = df.sort_values(by="Average", ascending= False).head(3)
print("\n Top 3 Students:")
print(top_3[["Name","Average"]])
plt.bar(df["Name"], df["Average"])
plt.title("Average Marks")
plt.xlabel("Student")
plt.ylabel("Average")
plt.show()
