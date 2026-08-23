# Leader board Analyser

# Part1. Head tail pattern
a=[123,45,345,54,34]
print("head tail pattern:")

print("full leaderboard :",a)
print("head:",a[0])
print("tail:",a[1:])
print("head of tail:",a[1:][0])
print("tail of tail:",a[1:][1:])
print()

# Part2. Base case for list
print("base case for list:")
def list(a):
    print('lenght of leaderboard:',len(a))
    if len(a)==1:
        print("base case reached:",a[0])
        return
    list(a[1:])

list([123,45,345,54,34])
print()

# Part3. Sorted check with recursion

print("sorted check with recurssion:")
def sort(a):
    if len(a)<=1:
        return True
    return a[0]<=a[1] and sort(a[1:])
print('sorted list:',list([123,45,345,54,34]))
print()

# Part4. Sum of a list with recursion

print("Sum of a list with recursion:")

def rec(a):
    if len(a)==1:
        return a[0]
    return a[0] + rec(a[1:])

print("total score:",rec(a))
print()

# Part5. Largest element with recursion

def large(a):
    if len(a)==1:
        return a[0]
    return max(a[0],large(a[1:]))

ind=large(a)
print("index:",a.index(ind)+1)
print("largest element:",large(a))
print()


