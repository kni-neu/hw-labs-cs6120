import numpy as np

# Data from quiz sources [cite: 14, 15]
states = ['N', 'V']
pi = np.array([0.6, 0.4]) 
A = np.array([[0.7, 0.3], [0.4, 0.6]])
B = np.array([[0.5, 0.2], [0.3, 0.8]])
obs = [0, 1] # time, flies

def viterbi():
    delta = np.zeros((2, 2))
    # Initialization [cite: 19]
    delta[:, 0] = pi * B[:, obs[0]]
    # Recursion [cite: 22]
    for t in range(1, 2):
        for s in range(2):
            delta[s, t] = np.max(delta[:, t-1] * A[:, s]) * B[s, obs[t]]
    return delta

print("Trellis Scores (Rows=States, Cols=Time):")
print(viterbi())
