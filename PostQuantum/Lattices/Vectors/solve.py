import numpy as np
v, w, u = np.array([2,6,3]), np.array([1,0,0]), np.array([7,7,2])
# 3 * (2v - w) . 2u  = 6 * ((2v-w) . u)
print(int(3 * np.dot(2*v - w, 2*u)))
#702
