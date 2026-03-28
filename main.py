
#Task 0
'''
for i in range(10):
    print("Hi", 1)

#Task1
my_list = [1, "word", 3.14, True]
iterator = iter(my_list)
print(iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
#Task2
my_list = [1, "word", 3.14, True]
iterator = iter(my_list)
for item in iterator:
    print(item)
#Task3
class Counter:
    def __init__(self, max_number):
        self.i = 0
        self.max_number = max_number
    def __iter__(self):
        self.i = 0
        return self
    def __next__(self):
        self.i += 1
        if self.i > self.max_number:
            raise StopIteration
        return self.i
c =Counter(10)
for i in c:
    print(i)
'''
#Task4
def raise_to_degrees(number, degree):
    i = 0
    for i in range(degree+1):
        yield number**i
        i = i + 1

result = raise_to_degrees(12, 3)
print(result)
for _ in result:
    print(_)
