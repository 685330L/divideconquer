#!/usr/bin/env python3

import sys

def divideConquer(arr, tmp, check):
    if len(arr) < 2: #base case 1; only 1 or less in the array
        return tmp
    
    mid = len(arr)// 2
    left = arr[:mid]
    right = arr[mid:]

    dayOne = arr[0]
    dayTwo = arr[1]

    if (tmp[1] < dayOne and check.index(dayOne) > check.index(tmp[0])): #set sell day first
        tmp[1] = dayOne
    if (check.index(dayOne) < check.index(tmp[1]) and tmp[0] > dayOne): # checking day0 is behind sell
        tmp[0] = dayOne
    if tmp[1] < dayTwo: #keeping sell ahead
        tmp[1] = dayTwo
        if tmp[0] > dayOne:
            tmp[0] = dayOne

    divideConquer(left, tmp, check)
    divideConquer(right, tmp, check)

    return tmp

if __name__ == "__main__" :
    nFile = sys.argv[1] 

    f = open(nFile, 'r')
    lines = f.readlines()
    arr = []
    end = []

    for line in lines: 
        arr.append(float(line)) #changing to a float array

    if (len(arr) <= 1) :
        ans = 0.0
    else:
        tmp = [arr[0], arr[len(arr) - 1]]
    end = divideConquer(arr, tmp, arr)
    
    ans = end[1] - end[0]
    
    print("The optimal solution for " + nFile + " is " + "{:.2f}".format(ans) + ".")

    f.close()
