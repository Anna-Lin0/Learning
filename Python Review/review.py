# dynamically typed langauage ( determined at run time)
n, m = 1, "abc" 
i = 0
# incrementing 
i = i + 1
i +=1 
# no i ++

# -------------- If statements ------------
# None is the Null

# if statements dont need parenthesis, just use indentation and colons
if n > 2:
    n -= 1
elif n == 2:
    n = 1

# parenthesis for multi-line conditions
# and = && 
# or = || but all and all, we just use "and" and "or" for conditions in places like if statements

# -------------- while loops --------------

# while loops
n = 0
while n < 5:
    print(n)
    n += 1
# -------------- for loops ---------------

# for loop
for i in range(5):
    print(i)

# range(start, end but not including, incrementing by how much)
for i in range(5, 1, -1):
    print(i)

# -------------- division ------------------
#division is decimal by default
print(5/2) # = 2.5 not 
print(5//2) # = rounds down to a full integer equals to 2
# CAREFUL: most langauges round towards 0 but by default its still rounding down in python, even negative numbers

# work around for rounding towards zero is to convert to an int after decimal division 
print(int(-3 / 2))

# -------------- Modulo -----------------
# modulo is a little funky too 
print(10 % 3) # = 1
print(-10 % 3) # = 2 (weird)
#to be consistent in other lanaguges, you would need to import math
import math
print(math.fmod(-10, 3)) # = -1.0

# -------------- Math -----------------
#MATH HELPERS
print(math.floor(3/2))
print(math.ceil(3/2))
print(math.sqrt(2))
print(math.pow(2, 3) )

# Max and Min integers
float("inf") # infinity 
float("-inf")
# python numbers are infinite so they never overflow

# -------------- Arrays -----------------
# Arrays (called lists in python)
arr = [1, 2, 3]
# initializing an array with size n with default value 1
n = 5
arr = [1] * n
#list intiialization using for
arr = [i for i in range(5)] # does [0, 1, 2, 3, 4, 5]
arr = [i+i for i in range(5)] # does [0, 2, 4, 6, 8, 10]
arr = [[0] * 4 for i in range(4)] # makes a 4X4 of all zeros


# can be used as a stack
arr.append(4) # pushed onto the end of the list
arr.pop() # popped from the end of the list too
arr.insert(1, 7) # can also insert(where @ index, what u want) (big O(n))

# to reassign a value in an array its constant time
arr[0] = 6

# indexing negative values just start from the end at -1 and goes from there (-2, -3, ...)
arr[-1] # = last value not out of bounds

# Sublists (slicing)
arr = [1, 2, 3, 4]
print(arr[1:3]) # arr[from included, to included] [2, 3]

# unpacking
a, b, c = [1, 2, 3]
# but this has to be the same amount of variables to how many elements in the arr

# iterating through arr
for i in range(len(arr)): # indexing
    print(arr[i])

for n in arr: # without index
    print(n)

for i, n in enumerate(arr): # gives both index and value
    print(i, n)

# want to go through 2 arrays at once?
nums1 = [2, 4, 6]
nums2 = [1, 3, 5]
for n1, n2 in zip(nums1, nums2):
    print(n1, n2)

nums1.reverse() # reverses it no duh

nums2.sort() # accending order by default, in the parenthesis (reverse = True) and it will go from big to small

# Can sort an array of strings, just that they will be in alphabetical order. 
arr.sort(key = lambda x: len(x)) # this sorts by length of the string instead

# -------------- Strings -----------------

# Strings can be treated like an array
s = "abcdefghijk"
print(s[0:2])
# but they are not mutable
s[0] = "A" # not possible
# but 
s += "lmno" # looks like its adding on but really it means it made a new string

print(int("123") + int("123")) # = 246
print(str(123) + str(123)) # = "123123"

print(ord("a")) # gets the ASCII value of the char
strings = ["ab", "cd", "ef"]
print(".".join(strings)) # = abcdef it joins it all together with the "" and that can be changed

# ----------------- Queues -----------------------
from collections import deque

queue = deque()
queue.append(1) # adds to the right
queue.append(2)
queue.pop()
queue.popleft() # can pop from the left which is in constant time
queue.appendleft(1) # addes to the left (front of the queue)

# ----------------- HashSet -----------------------
mySet = set() # search and insert in constant time
mySet.add(1)
mySet.add(2)
print(len(mySet))
print(1 in mySet) #returns false or true
mySet.remove(2)
# no dupes
#list to set
set([1, 2, 3, 4, 5])
#set comprehension
mySet = {i for i in range(1, 6)}

# ----------------- HashMap (aka dict)-----------------------
myDict = {}
myDict = {"pikmin": 108}
myDict["anna"] = 90
print("anna" in myDict) # true of false
# cant have duplicate keys
myDict.pop("pikmin")

# dict comprehension 
myMap = {i : 2*i for i in range(4)} # makes i the key, and the 2*i as the value

# looping through maps
myPikmin = {"Red": 20, "Blue" :10, "Yellow": 20 ,"Ice": 1}
for pikmin in myPikmin:# iterate by key
    print(pikmin, myPikmin[pikmin])

for val in myPikmin.values(): # just the values
    print(val)

for key, val in myPikmin.items(): # iterate by item
    print(key, val)

# ----------------- Tupples -----------------------
tup = (1, 2, 3) # like arrays but with parenthesis instead of []
# they are immutable
# still can index them tho
tup[0]
tup[2]
# they are more used as immutable keys for hash maps
myMap = { (1, 2): 3}
mySet = set()
mySet.add((1, 2))
print((1, 2) in mySet)
# why cant we use lists? they cant be used as keys for neither hashmaps or sets. aren't hashable


# ----------------- Heaps -----------------------
import heapq
#under the hood they are arrays

minHeap = []
heapq.heappush(minHeap, 3)
heapq.heappush(minHeap, 2)
heapq.heappush(minHeap, 4)
heapq.heappush(minHeap, 8)
 
print(minHeap[0])
while len(minHeap):
    print(heapq.heappop(minHeap)) # pop the root ( smallest to largest rn)

# no maxheap by default
# but we can just multiply by -1 and use min heaps 
maxHeap = []
heapq.heappush(maxHeap, -3)
heapq.heappush(maxHeap, -2)
heapq.heappush(maxHeap, -5)
 
# when undoing it, just multiply by -1 again
print(-1 * maxHeap[0])

while len(maxHeap):
    print(-1 * heapq.heappop(maxHeap))

#build a heap from initial values
arr = [2, 4, 6, 8, 10, 3, 5, 1]
heapq.heapify(arr)
while arr:
    print(heapq.heappop(arr))

# ----------------- Functions -----------------------
def myFunc(n, m):
    return n+m

# nested function 
def outer(a, b):
    c = "c"

    def inner():
        return a + b + c
    return inner()
print(outer("a", "b"))

def double( arr, val):
    def helper():
        # you can modify the array just fine
        for i, n in enumerate(arr):
            arr[i] *= 2
        # but when it comes to val, you need to use the nonlocal keyword
        nonlocal val
        val *= 2

    helper()
    print(arr, val)

nums = [1, 2]
val = 3
double(nums, val)

# ----------------- Classes -----------------------
class MyClass:
    #Constructor
    def __init__(self, nums):
        self.nums = nums
        self.size = len(nums)

    def getLength(self):
        return self.size
    
    