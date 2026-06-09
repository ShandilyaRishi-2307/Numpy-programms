import numpy as np
#data structure: [res id,2021sales,2022sales,2023sales,2024sales]
sales_data = np.array([
    [1,150000,160000,170000,180000],
    [2,200000,210000,220000,230000],
    [3,250000,260000,270000,280000],
    [4,300000,310000,320000,330000],
    [5,350000,360000,370000,380000]
])
print("====company sales analysis====")
print("Sales Data shape:", sales_data.shape)
print("sample data for first three ret:",sales_data[0:3,:])
print("\n")
# total sales per year 
print(np.sum(sales_data[:,1:],axis=0)) #axis 0 represent col wise
print(np.sum(sales_data[:,1:],axis=1)) #axis 1 represent row wise

min=np.min(sales_data[:,1:],axis=1) #min sales per year
print("min:",min)
max=np.max(sales_data[:,1:],axis=1) #max sales per year
print(max)
avg=np.mean(sales_data[:,1:],axis=1) #avg sales per year
print(avg)

# a=np.linspace(0,50,num=5)
# print(a)

# array_example = np.array([[[0, 1, 2, 3],
#                            [4, 5, 6, 7]],
#                           [[0, 1, 2, 3],
#                            [4, 5, 6, 7]],
#                           [[0 ,1 ,2, 3],
#                            [4, 5, 6, 7]]])
# print(array_example.shape)