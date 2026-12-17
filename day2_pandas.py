import pandas as pd
fruits=pd.DataFrame({
    "name": ["Apple", "Mango", "Banana"],
    "price":[120, 90, 40],
    "qty":[5,10,20],
})
# print(fruits)
# print(fruits["price"])
# print(fruits["price"].max())
# print(fruits["price"].min())
# print(fruits["price"]*2)
# print(fruits["price"]>50)
# print(fruits[fruits["price"]>50])


df=pd.DataFrame({
    "name": ["Shaik", "Akhil", "Faiz"],
    "maths": [67,70,52],
    "science": [68, 98, 56],
    "english": [69, 63, 60],
})
print(df)
print(df["maths"].mean())
print(df[df["science"]>60])
print(df[["maths", "science", "english"]].mean(axis=1))
print(df.sort_values("science", ascending=False))
