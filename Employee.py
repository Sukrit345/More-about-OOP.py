class Employee:

	def __init__(self):
		print('Employee created!')
	def __del__(self):
		print('Destructor called...')

def Creat_object():
	print('making object...')
	obj = Employee()
	print('function end...')
	return obj

print('Calling Creat_object function')
obj = Creat_object()
print('Program end')
