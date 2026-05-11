""" MA3.py

Student:
Mail:
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
import numpy as np
from statistics import mean 
from time import perf_counter as pc

def approximate_pi(n): # Ex1
    #n is the number of points
    # Write your code here
    count = 1
    coord = []
    while count <= n:
        coord.append([random.uniform(-1, 1), random.uniform(-1, 1)])
        count += 1
    red = []
    blue =[]
    for x, y in coord:
        if x**2 + y**2 <= float(1):
            red.append([x,y])
        else:
            blue.append([x,y])
            
    pi = float(4*(len(red)/n))
    
    xr = list(p[0] for p in red)
    yr = list(p[1] for p in red)
    xb = list(p[0] for p in blue)
    yb = list(p[1] for p in blue)
    
    plt.plot(xr, yr, '.', color='red')
    plt.plot(xb, yb, '.', color='blue')
    plt.savefig('approx_pi.png')
    
    print(n, pi)
        
    return pi

def sphere_volume(n, d): #Ex2, approximation
    #n is the number of points
    # d is the number of dimensions of the sphere
    coords = []
    count = 1
    while count <= n:
        coord = [random.uniform(-1, 1) for i in range(d)]
        coords.append(coord)
        count +=1

    coords_sqrd = [[elem**2 for elem in coord] for coord in coords]
    coords_added = [sum(elem) for elem in coords_sqrd]  
    red = list(filter(lambda x: x<=1, coords_added))
    
    vol = float((2**d)*len(red)/n)
    return vol

def hypersphere_exact(n,d): #Ex2, real value
    #n is the number of points
    # d is the number of dimensions of the sphere 
    vol = (np.pi**(d/2))/m.gamma((d/2)+1)
    return vol

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
      #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    with future.ProcessPoolExecutor() as ex:
        results = list(ex.map(sphere_volume, [n]*np, [d]*np))
    average = sum(results)/len(results)
    return average




#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    coords = []
    count = 1
    while count <= n:
        with future.ProcessPoolExecutor() as ex:
            coord = [random.uniform(-1, 1) for i in range(d)]
            list(ex.map(lambda x: x**2, coord))
        coords.append(coord)
        count +=1
    with future.ProcessPoolExecutor() as ex:
        coords_added = list(ex.map(sum(), coords))
    red = list(filter(lambda x: x<=1, coords_added))
    
    vol = float((2**d)*len(red)/n)
    return vol
    
    
def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    average = 0
    for y in range (10):
        average += sphere_volume(n,d)
    average /= 10
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}") #6.129965300002368
    print('Average:',average) #1.8698, 1.8493
    print("What is parallel time?")
    start = pc()
    sphere_volume_parallel1(n, d)
    stop = pc()
    print(f'Parallel time of {d} and {n}: {stop-start}') #2.2751193000003695
    print('Average:',sphere_volume_parallel1(n, d))
    
    
    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")
    start = pc()
    sphere_volume_parallel2(n, d)
    stop = pc()
    print(f'Parallel time of {d} and {n}: {stop-start}')
    

if __name__ == '__main__':
	main()
