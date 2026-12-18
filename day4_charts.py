import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("students.csv")
df=df.drop_duplicates()
df["maths"]=df["maths"].fillna(df["maths"].mean())
df["science"]=df["science"].fillna(df["science"].mean())

df["average"]=df[["maths", "science", "english"]].mean(axis=1)
print(df)

plt.bar(df["name"], df["average"])
plt.title("Average marks per student")
plt.xlabel("Student")
plt.ylabel("Average marks")
plt.savefig("average_marks.png")
plt.show()

plt.figure()
#"Faiz,Shaik and Zoya follow a clear upward trend, but Akhil and Ravi don`t fit it, so with only five students the pattern is weak."
plt.scatter(df["maths"], df["science"])
plt.title("Maths VS Science Marks")
plt.xlabel("Maths marks")
plt.ylabel("Science marks")
plt.savefig("maths_vs_science.png")
plt.show()