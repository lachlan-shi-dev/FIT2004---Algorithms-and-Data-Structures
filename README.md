# FIT2004---Algorithms-and-Data-Structures

Assignment 1:

Q1: 
Overview

This problem determines whether exactly T students can be allocated to buses while satisfying distance constraints, bus capacity limits, and the requirement that all buses are used.

Approach

Model the city as a graph using adjacency dictionaries.

Use Dijkstra’s algorithm to compute shortest path distances.

Assign students to buses if they are within distance D, while respecting capacity constraints.

Complexity

Time: O(R log L + S · T)

Space: O(S + L + R)

Output

Returns a list of student-to-bus allocations or None if no valid solution exists.

Q2:
Overview

Finds the most frequent pattern of length K across multiple song note sequences. Patterns that differ only by a key shift (transposition) are treated as the same pattern.

Approach

All subsequences are preprocessed and normalised to remove key differences. Each pattern is counted once per song, and the most frequent pattern for each length is stored.

Complexity

Preprocessing: O(NM²) time, O(NM) space

Query (getFrequentPattern): O(K)

Where N is the number of songs and M is the maximum sequence length.

Output

Returns a list of characters representing one most frequent pattern of length K.