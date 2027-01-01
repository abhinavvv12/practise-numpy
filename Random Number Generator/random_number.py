import numpy as np

rng = np.random.default_rng()

print("20 random integers: ")
nums = rng.integers(low=1, high=100,size=20,endpoint=True)
print(nums)
# print(type(nums))

even_nos = nums[nums%2 == 0]
odd_nos = nums[nums%2 != 0]
print("even no's are: ",even_nos)
print("odd no's are: ",odd_nos)
unique_nos = np.unique(nums)
print("unique no's are: ",np.unique(nums))

reshaped_arr = np.reshape(nums,(4,5))
print("Row wise sum: ", np.sum(nums, axis = 0))
print("Column wise sum: ", np.sum(nums, axis = 0))
