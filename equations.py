# Newton's Gravitational Constant, approx. 6.6743×10−11 m3⋅kg−1⋅s−2
G = 6.6743 * (10**(-11))
# The Speed of Light
c = 299792458 
# Planck's Constant
h = 6.626068 * (10**-34)

def force (m, a):
    return m*a

def acceleration (F, m):
    return F/m

def gravitationalForce (m1, m2, r):
    return G * ((m1 * m2) / (r**2))