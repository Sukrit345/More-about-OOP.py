class Pair_elements:
	def two_sum(self,nums, target):
		lookup = {}
		
		for i, num in enumerate(nums):
			if target - num in lookup:
				return (lookup[target - num], i )
			lookup[num] = i

value = int(input('Enter sum for whome you want to make search: '))
print("index1 = %d , index2 = %d" % Pair_elements.two_sum((10,20,30,40,50,60,70), 20))

