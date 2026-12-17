import numpy as np

# arr=np.array([67, 68, 69])
# print(arr.shape)
# print(arr.mean())
# print(arr+10)


# grid=np.array([[1,2,3], [4,5,6]])
# print(grid.shape)
# print(grid[0, 1])
# print(grid[:,0])
# #1.
# pyy=np.array([2,3,4,5,7])
# print(pyy.sum())
# print(pyy.mean())
# print(pyy.max())
# print(pyy.min())

# #2.
# marks=np.array([54,34,60,84,88,90])
# print(marks[marks>60])

# #3.
# a=np.arange(1,10).reshape(3,3)
# print(a[1, :])
# print(a[:, 2])
# print(a.sum(axis=1))
# print(a)

# # 4
# temps=np.array([67, 68, 69])
# avg=temps.mean()
# print(f"{avg:.2f}")

# temp=np.array([52, 56, 60])
# avgs=temp.mean()
# print(f"{avgs:.2f}")

# print([1,2,3]*2)
# print(np.array([1,2,3])*2)
# #1
# ar=np.array([[1,2,3,4],[5,6,7,8]])
# print(ar.shape)
# # #2
# # #
# marks = np.array([54, 34, 60, 84, 88, 90])
# mask=marks > 60
# print(mask)
# print(marks[mask])
# keeps only the marks that are greaterthan 60 and returns output

prices=np.array([40,25,60,10])
# print(np.sort(prices))
# print(prices.argmax())
print(prices[(prices>20) & (prices<50)])


 
 
# grid=np.array([[1,2,3], [4,5,6]])
# print(grid.sum(axis=0))
# print(grid.sum(axis=1))