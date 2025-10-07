""" MA3.py

Student: Qinglongxi Chen
Mail: qich5654@student.uu.se
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc

def approximate_pi(n): # Ex1
    #n is the number of points
    # Write your code here
    pic = 0
    xi = []
    yi = []
    xo = []
    yo = []

    for _ in range(n):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)

        if x**2 + y**2 <= 1:
            pic += 1
            xi.append(x)
            yi.append(y)

        else:
            xo.append(x)
            yo.append(y)

    pi_ap = 4 * pic/n
    print("The number of points: %d" % (n))
    print("The approximation of π: %f" % (pi_ap))

    # Scatterplot
    plt.figure(figsize=(8, 8))
    plt.scatter(xi, yi, color = "red")
    plt.scatter(xo, yo, color = "blue")
    plt.xlim(-1, 1)
    plt.ylim(-1, 1)
    figname = "mcap" + str(n) + ".png"
    plt.savefig(figname)
    plt.close()

    return pi_ap

def sphere_volume(n, d, r:float=1): #Ex2, approximation
    #n is the number of points
    # d is the number of dimensions of the sphere 
    points = [[random.uniform(-r, r) for _ in range(d)] for _ in range(n)] # Comprehension

    distances = map(lambda x: m.sqrt(sum(i**2 for i in x)),  points)
    pinside = list(filter(lambda y: y <= r, distances))
    v_hypercube = (2 * r) ** d
    v_estimate = v_hypercube * len(pinside)/n

    return v_estimate 

def hypersphere_exact(d, r:float=1): #Ex2, real value
    # d is the number of dimensions of the sphere
    v_exact =  (m.pi ** (d/2)) * (r ** d) / m.gamma(d/2 + 1)
    return v_exact

#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
    # n is the number of points
    # d is the number of dimensions of the sphere
    # np is the number of processes
    
    with future.ProcessPoolExecutor() as ex:
        p1 = [n] * np
        p2 = [d] * np
        vs = list(ex.map(sphere_volume, p1, p2))

    va = sum(vs)/np
    return va

#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    # n is the number of points
    # d is the number of dimensions of the sphere
    # np is the number of processes
    with future.ProcessPoolExecutor(np) as ex:
        v = ex.submit(sphere_volume, n, d)

    return v.result()
    
def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(d)} m^{d} ")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(d)} m^{d} ")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range (10):
        sphere_volume(n,d)
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    
    

if __name__ == '__main__':
	main()
