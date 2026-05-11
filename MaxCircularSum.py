# standard kandanes  algortihm to find  maximum subarray sum
def kandane(a):
    n = len(a)
    max_so_far = 0
    max_ending_here = 0
    for i in range(0,n):
        max_ending_here  = max_ending_here + a[i]
        if (max_ending_here < 0):
            max_ending_here = 0
        if(max_so_far < max_ending_here) :
            max_so_far = max_ending_here
    return max_so_far
# the sum returns maximum circular contagius sum in
def maxCirsularsum(a):
    n = len(a)
    # apply kandadne algoif no sircular is needed
    max_kandane = kandane(a)
    #find sum of all alemnet adn invert them
    maax_wrap = 0
    for i in range(0,n):
        maax_wrap += a[i]
        a[i] = -a[i]
        #apply kedance algo  to find minimum inverted subarray
    maax_wrap = maax_wrap + kandane(a)
        #the maximum sircuar sum will be a minimum if 2 sums
    if maax_wrap > max_kandane:
        return maax_wrap
    else:
        return max_kandane
a = [11,10,-20,5,-3,-5,8,-13,10]
print("Maximum circular sum is: ",maxCirsularsum(a))
