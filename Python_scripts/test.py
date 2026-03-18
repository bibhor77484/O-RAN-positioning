import numpy as np
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

withoutAnt1 = np.load('/home/bkumar2/Documents/Research/O-RAN positioning/Data/withoutAnt1.npy')
withoutAnt2 = np.load('/home/bkumar2/Documents/Research/O-RAN positioning/Data/withoutAnt2.npy')
withoutAnt3 = np.load('/home/bkumar2/Documents/Research/O-RAN positioning/Data/withoutAnt3.npy')
withoutAnt4 = np.load('/home/bkumar2/Documents/Research/O-RAN positioning/Data/withoutAnt4.npy')
# withoutAnt5 = np.load('/home/bkumar2/Documents/Research/O-RAN positioning/Data/withoutAnt5.npy')
# withoutAnt6 = np.load('/home/bkumar2/Documents/Research/O-RAN positioning/Data/withoutAnt6.npy')

combined = np.concatenate([withoutAnt1, withoutAnt2, withoutAnt3, withoutAnt4], axis=0)
delta = combined[:, 1:4] - np.tile(combined[:, 0:1], [1,3])

plt.plot(np.arange(0, np.shape(delta)[0], 1), delta)
plt.xlabel("SRS measurement snapshots", fontsize=24)
plt.ylabel("Delay in ns", fontsize=24)
plt.xticks(fontsize=24)
plt.yticks(fontsize=24)
plt.legend(['Diff. between Ant 1 and 0', 'Diff. between Ant 2 and 0', 'Diff. between Ant 3 and 0'], fontsize=30)

a = 0
plt.plot(a*np.ones(2), np.array([-75, 100]), linewidth=3, linestyle='dashed', color='red')

a = a + np.shape(withoutAnt1)[0]
plt.plot(a*np.ones(2), np.array([-75, 100]), linewidth=3, linestyle='dashed', color='red')

a = a + np.shape(withoutAnt2)[0]
plt.plot(a*np.ones(2), np.array([-75, 100]), linewidth=3, linestyle='dashed', color='red')

a = a + np.shape(withoutAnt3)[0]
plt.plot(a*np.ones(2), np.array([-75, 100]), linewidth=3, linestyle='dashed', color='red')

# a = a + np.shape(withoutAnt4)[0]
# plt.plot(a*np.ones(2), np.array([-75, 100]), linewidth=3, linestyle='dashed', color='red')

# a = a + np.shape(withoutAnt5)[0]
# plt.plot(a*np.ones(2), np.array([-75, 100]), linewidth=3, linestyle='dashed', color='red')

plt.show()