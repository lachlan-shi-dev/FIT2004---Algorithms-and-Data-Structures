# -------------- Problem 1 --------------------------------------------
import heapq
import math

def build_adjacency_list(edges:list[tuple], L:int) -> list[list[tuple]]:
    '''
    Function Description:
        Builds an adjacency list where each node is the index of the list and stores its neighbours as values

    Args:
        edges (list) : The edges connecting u -> v to create the adj list
        L (int)      : The number of nodes in the adj list

    Returns:
        the adj list
        
    Time Complexity:
        O(E) worst case time complexity, where E = len(edges)
    Time Complexity Analysis:
        The for loop loops through each edge meaning it iterates len(edges) times

    Aux Space Complexity:
        O(L) worst case space complexity, where L = number of nodes
    Aux Space Complexity Analysis:
        A list of size L is created and nothing else
    '''
    # Initialise adj list 
    adj_list = [[] for _ in range(L)]

    # Populate adj list
    for edge in edges:
        u, v, w = edge[0], edge[1], edge[2]
        # Add edge going from u->v and v->u into adj list for undirected graph
        adj_list[u].append((v,w))
        adj_list[v].append((u,w))
        
    return adj_list

def dijkstra(adj_list:list[list[tuple]], source:int) -> list[int]:
    '''
    Function Description:
        Performs dijkstra's algorithm to compute the shortest path from the source to every other node

    Args:
        adj_list (list) : The graph to traverse through and find the shortest path
        source (int)                 : The source node

    Returns:
        dist (list) array that stores all the closest distances to source node

    Time Complexity (worse):
        O(R*logL) where R = total number of edges and L = the total number of nodes
    Time Complexity Analysis:
        The priority queue takes log L time and we traverse through each edge + node but
        the number of edges is larger than nodes, so we take O(R*logL) instead of O(L*logL)
        are 

    Aux Space Complexity (worse):
        O(L) where L = the number of nodes
    Aux Space Complexity Analysis:
        The dist array is initialised with size L
    '''
    # Create distance array with all nodes set to infinite distances
    dist = [math.inf] * len(adj_list)
    dist[source] = 0
    # Initialise priority queue as list of tuples with (t[0] = node, t[1] = dist in node)
    priority_queue = []
    heapq.heappush(priority_queue, (source, 0)) 
    # While priority queue is not empty
    while priority_queue:
        u, key = heapq.heappop(priority_queue)
        if dist[u] == key: # Only process the up-to date entry
            for edge in adj_list[u]:
                v, w = edge[0], edge[1]
                # Perform relaxation
                if dist[v] > dist[u] + w:
                    dist[v] = dist[u] + w
                    heapq.heappush(priority_queue, (v, dist[v]))
    return dist

def counter(array:list[int], key:int):
    '''
    Function Description:
        Count occurences of values that do not match the key

    Args:
        array (list) : The array of values to be compared with
        key (int)    : The value to compare with

    Returns:
        the count (int) of the nunmber of occurrences of mismatches with the key

    Time Complexity:
        O(n) worst case time complexity, where n = len(array)
    Time Complexity Justification:
        There is only 1 for loop running for a max of len(array) iterations

    Aux Space Complexity:
        O(n) worst case space complexity, where n = len(array)
    Aux Space Complexity Justification:
        The array stores len(array) of memory
    '''
    count = 0
    for i in range(len(array)):
        if array[i] != key:
            count += 1
    return count

def assign_students(students:list[int], buses:list[tuple], T:int, student_to_buses:list[list[int]]):
    '''    
    Function Description:
        Assigns each student to a bus based on certain criteria   

    Time Complexity (worse):
        O(S*B) where S = len(students) and B = len(buses) 
    Time Complexity Analysis:
        The nested for loops with teh most iterations are when iterating through
        each student then each bus the student can take which comes down to worst 
        case O(S*B) which is still smaller than O(S*T)

    Aux Space Complexity:
        O(S + B) where S = len(students) and B = len(buses)
    Aux Space Complexity Analysis:
        The assigned list takes up S space and bus_load takes up B space
    '''
    assigned = [-1] * len(students) # Initially all students are unassigned with -1
    bus_load = [0] * len(buses)

    # Assign students that have only 1 bus reachable
    remaining_students = []
    for student_id in range(len(student_to_buses)): 
        buses_reachable = student_to_buses[student_id]
        # Check for student with only 1 bus reachable
        if len(buses_reachable) == 1:
            bus_id = buses_reachable[0]
            assigned[student_id] = bus_id
            bus_load[bus_id] += 1
        else:
            remaining_students.append(student_id)

    # Try assign each student remaining to a bus that has not hit min cap yet
    still_remaining = []
    for student_id in remaining_students:
        assign_student = False # Keeps track of the student assign status
        for bus_id in student_to_buses[student_id]:
            bus_min_cap = buses[bus_id][1]
            # Assign student to bus that hasn't reached min cap
            if bus_load[bus_id] < bus_min_cap:
                assigned[student_id] = bus_id
                bus_load[bus_id] += 1
                assign_student = True
                break
        if not assign_student:
            still_remaining.append(student_id)
    
    # Calculate the number of students currently assigned 
    remaining_students = still_remaining
    students_assigned_current = len(assigned) - len(remaining_students)

    # Remove students if assigned students > T
    if students_assigned_current > T:
        students_required = students_assigned_current - T
        # Remove assigned students to satisfy T condition
        for student_id, bus_id in enumerate(assigned):
            # We only care about assigned students
            if bus_id == -1:
                continue
            if students_required == 0:
                # T condition has been met
                break
            # Deassign a student only if the bus min cap has been exceeded
            for bus_id in student_to_buses[student_id]:
                bus_min_cap = buses[bus_id][1]
                if bus_load[bus_id] > bus_min_cap:
                    assigned[student_id] = -1
                    bus_load[bus_id] -= 1
                    students_required -= 1
                    break

    # Assign more students if assigned students < T
    elif students_assigned_current < T:
        students_required = T - students_assigned_current
        # Assign last remaining students to satisfy T condition
        for student_id in remaining_students:
            if students_required == 0:
                # T condition has been met
                break
            # Find a bus with empty space for a student to be assigned
            for bus_id in student_to_buses[student_id]:
                bus_max_cap = buses[bus_id][2]
                if bus_load[bus_id] < bus_max_cap:
                    assigned[student_id] = bus_id
                    bus_load[bus_id] += 1
                    students_required -= 1
                    break
    
    # Check final constraints before returning
    total_assigned = counter(assigned, -1)

    # T constraint
    if total_assigned != T:
        return None
    
    # bus min/max cap and if all buses used constraint
    for bus_id, (_, bus_min_cap, bus_max_cap) in enumerate(buses):
        if not (bus_min_cap <= bus_load[bus_id] <= bus_max_cap):
            return None

    return assigned

def assign(L:int, roads:list[tuple], students:list[int], buses:list[tuple], D:int, T:int) -> list[int] | None: 
    '''
    Function Description:
        Tries to assign T students to buses while abiding by all the constraints
    Approach Description:
        I used an adjacency list to store all the adjacent nodes to each node which is basically a graph. I didn't use an
        adjacency matrix becaused it required too much space. I then performed dijkstras algorithm to solve the shortest
        path problem and used it on each bus pick up location. This way the time complexity is not too large if we were to
        go from all buses. Performing dijkstras on each nus pickup location generated a list of nearby locations in the area
        of each bus stop which can add neabry students to the reachable list. Once I got the reachable list that mapped each 
        bus location to reachable students, I made a bus_to_students and student_to_buses lists to make it easier for the 
        assigning later on. For the assigning I did the following.

        1. I assigned those students with only 1 reachable bus first
        2. I then tried assigning each remaining student leftover from step 1 into each bus. However, when a bus has reached its min capacity. 
            You dont add anymore students to that bus and go for different buses
        3. After step 2, if there is anymore students remaining. We need to first calculate how many students have been assigned
        4. If the number of students assigned exceeds T, then we delete as much required but also keeping in mind we delete from buses whose
         min capacity is exceeded
        5. If the number of students assigned is smaller than T, then we find any bus that is not fulll and insert the required amount of students

        Finally when all done, we compare the conditions: The T condition and the condition that the bus load is within the range from min cap to max cap. 
        This simultaneously checks all buses have been used

    Time Complexity (worse case):
        O(S*T + L + R*logL) wwhere S = len(students), T = number of students to board bus required, R = len(roads), L = number of locations
    Time Complexity Analysis:
        Performing dijkstra's algorithm takes O(R*logL) then to do it for each bus pick_up point where the max number of bus pickup points
        is 18. The outer loop runs in constant time meaning O(R*logL) is used for performing dijkstras on each bus pickup point. Then 
        assign_students time complexity is O(S*T) which gives the worst time complexity to be O(S*T + L + R*logL)

    Aux Space Complexity (worse):
        O(S + L + R) where S = len(students), L = number of bus pickup points and R = len(roads)
    Aux Space Complexity Analysis:
        Its always a max of size S or L or R of space being used and not multiplied. The space of all buses can translate
        to T which is smaller than S
    '''
    bus_to_students = [[] for _ in range(len(buses))] 
    student_to_buses = [[] for _ in range(len(students))] 
    reachable_students = [[] for _ in range(L)] # Stores the reachable students at each bus pickup location 
    reachable = [] # Stores the students (id and location) that are reachable by a bus
    bus_pickup_locations = []

    adj_list = build_adjacency_list(roads, L) 

    # Get unique pickup locations of each bus and store it
    for bus in buses:
        pickup_loc = bus[0]
        if pickup_loc not in bus_pickup_locations:
            bus_pickup_locations.append(pickup_loc)

    # Get shortest path for each pickup location
    for bus_loc in bus_pickup_locations: # Loop runs at most 18 times
        dist = dijkstra(adj_list, bus_loc)
        # Add each student to reachable if they are located within range D
        for student_id, student_loc in enumerate(students):
            if dist[student_loc] <= D:
                reachable.append(student_id)
        reachable_students[bus_loc] = reachable
        reachable = [] # Reset for next iteration

    # Get a mapping from each bus to students
    for bus_id, bus in enumerate(buses):
        pickup_loc_index = bus[0]
        bus_to_students[bus_id] = reachable_students[pickup_loc_index]

    # Get a mapping from each student to buses
    for bus_id in range(len(bus_to_students)):
        for student_id in bus_to_students[bus_id]:
            student_to_buses[student_id].append(bus_id)

    # Check if it's even possible for each bus to hit its min cap
    for bus_id, bus in enumerate(buses):
        bus_min_cap = bus[1]
        if len(bus_to_students[bus_id]) < bus_min_cap:
            return None
    
    return assign_students(students, buses, T, student_to_buses)





# ----------------------------





# ----- Problem 2 ------------
class SuffixTrieNode:
    def __init__(self) -> None:
        '''
        Function Description:
            Initialise function which store the attributes of the suffix trie

        Args:
            None

        Returns:
            None

        Time Complexity:
            O(1) worst case time complexity
        Time Complexity Justification:
            All operations operate in O(1) time

        Aux Space Complexity:
            O(1) worst case space complexity
        Aux Space Complexity Analysis:
            Only constant amounts of data is being stored
        '''
        # We have notes from 0...25 and need to handle negative interval cases which is why the 
        # max difference between an interval 25 is doubled. The +1 is to support 0 indexing
        MAX_RANGE = 25 * 2 + 1
        # List of references to other nodes
        self.children = [None] * MAX_RANGE
        self.sequence_count = 0
        self.sequence_last_seen = -1
        self.first_index_in_substring = -1
        self.sequence_index = -1

class Analyser:
    '''
    Function Description:
        The initialiser function for Analyser

    Args:
        sequences (list) : list of sequences in string format ready for preprocessing
    
    Returns:
        None

    Time Complexity:
        O(NM^2) worse case time complexity, where N = number of sequences and
            M = longest subsequence in N
    Time Complexity Analysis:
        Time it takes to build suffix trie as calculated is O(NM^2) which dominates

    Aux Space Complexity:
        O(NM) worse case space complexity where N = number of sequences and 
            M = longest subsequence in N
    Aux Space Complexity Analysis:
        sequences stores N sequences and M max sequence lengths for each sequence. The 
        tree was set to none removes the O(NM^2) after preprocessing

    '''
    def __init__(self, sequences:list[str]) -> None:
        self.M = self.get_max_sequence_length(sequences)
        self.most_freq_substring_per_k = [[] for _ in range(self.M + 1)] # Indexes refer to k values
        self.best_count_per_k = [0] * (self.M + 1)
        # Stores all songs as numeric format to account for transpositions
        self.sequences = self.convert_sequences_to_numeric_format(sequences)
        self.max_diff = self.get_max_diff()
        self.root = SuffixTrieNode()
        self.build_suffix_trie()
        self.precompute_most_freq_paths()
        # After processing
        self.root = None

    def convert_sequences_to_numeric_format(self, sequences:list[list[str]]) -> list[list[int]]:
        '''
        Function Description:
            Converts all song notes from char format (e.g. a, b, z) to numerical format.
            We convert a,b,c ... z to 0,1,2 ... 25 using ASCII with ord('a') serving as
            the base

        Args:
            sequences (list) : List of strings to be converted to numbers

        Returns:
            the converted sequence (list) in a number format

        Time Complexity:
            O(NM) worse case time complexity, where N = number of sequences and M = longest
                subsequence in N    
        Time Complexity Analysis:
            The outer for loop runs O(N) time and the inner runs O(M) time worst case making 
            the worst case time complexity O(NM)

        Aux Space Complexity:
            O(NM) worst case space complexity, N = number of sequences, M = longest subsequence
                in N
        Aux Space Complexity Analysis:
            converted_sequences will store a list of lists. It stores N subsequences with each 
            subsequence worse case M. The converted_seq with worst case O(M) is dominated by
            O(NM)
        '''
        converted_sequences = []
        converted_seq = []
        for seq in sequences:
            # Convert each letter into its number representation
            for char in seq:
                result = ord(char) - ord('a') # Ensure letters a,b,c,...,z => 0,1,2,...,25
                converted_seq.append(result) 
            converted_sequences.append(converted_seq)
            converted_seq = [] # Reset for next iter
        return converted_sequences  

    def get_max_sequence_length(self, sequences:int) -> int:
        '''
        Function Description:
            Loops through all sequences and gets the max length sequence

        Args:
            sequences (list) : The sequences to traverse to finf the max sequence length

        Returns:
            The max sequence length (int)

        Time Complexity:
            O(n) worse case time complexity, where n = len(sequence)
        Time Complexity Analysis:
            We loop through n songs and the len() function takes O(1) time giving the
            worst case time complexity to be O(n)

        Aux Space Complexity:
            O(1) worse case space complexity
        Aux Space Complexity Analysis:
            The function doesn't create any new lists or other data structures
        '''
        max_length = 0
        # Loop through each sequence and return the longest sequence
        for seq in sequences:
            length = len(seq)
            if length > max_length:
                max_length = length
        return max_length

    def get_max_diff(self) -> int:
        '''
        Function Description:
            Gets the max difference between any current node and its base node 

        Args:
            None
        
        Returns:
            max difference (int) between a node and its base node

        Time Complexity:
            O(NM^2) worse case time complexity, where N = number of sequences and
                M = longest subsequence in N
        Time Complexity Analysis:
            We loop through sequence, then for each sequence, we start from each
            starting index and use it as the base for each contigous node after it
            and calculate the difference between each contigous node to the base 
            node. Searching through each sequence is O(N), then going through each
            base in a sequence is worst case O(M) and calculating the difference 
            for each contigous node after the base node to the base node is at 
            worst O(M) giving us O(NM^2)

        Aux Space Complexity:
            O(1) worse case space complexity
        Aux Space Complexity Analysis:
            No new lists or data needing n pieces of data are created
        '''
        max_diff = 0
        # Gets the difference between each node to its base and returns the max diff found
        for seq in self.sequences:
            for start_index in range(len(seq)):
                base = seq[start_index]
                for i in range(start_index, len(seq)):
                    diff = abs(seq[i] - base)
                    # Compare diff with max_diff and update max
                    if diff > max_diff:
                        max_diff = diff
        return max_diff

    def build_suffix_trie(self) -> None:
        '''
        Function Description:
            Builds a suffix trie to store all the sequences

        Args:
            None
        
        Returns:
            None

        Time Complexity:
            O(NM^2) worse case time complexity, where N = number of sequences and 
                M = max length of a subsequence in N
        Time Complexity Analysis:
            Outer loop runs O(N), then inner loop runs O(M) in its worst case and inserting
            into a suffix trie has O(M) worst case time complexity.

        Aux Space Complexity:
            O(NM^2) worse case space complexity, where N = number of sequences and 
                M = max length of a subsequence in N
        Aux Space Complexity Analysis:
            We are inserting N sequences. For each sequence of worst case size M, we are 
            inserting each suffix starting at the start index to M. This gives at most 
            M - start index nodes. Mathematically, we get M + (M-1) + (M-2) = M(M+1)/2 = M^2
            nodes in the trie. This translates to O(M^2) space and thus, we do this for N
            sequences giving the final worst case space complexity to be O(NM^2)
        '''
        # Insert each sequence into the suffix trie
        for sequence_index, sequence in enumerate(self.sequences):
            # Insert start node first into the suffix trie
            for start_index in range(len(sequence)):
                # The sequence index is used to keep record of all unique sequences in the nodes sequence_indices list
                self.insert_into_suffix_trie(sequence_index, start_index) 

    def insert_into_suffix_trie(self, sequence_index:int, start_index:int) -> None:
        '''
        Function Description:
            Inserts a sequence or subsequence into a suffix trie

        Args:
            sequence_index (int) : The sequence index that will be used to get the sequence
            start_index (int)    : The starting index from where the sequence starts in the trie

        Returns:
            None

        Time Complexity:
            O(M) worse case time complexity, where M = longest sequence in self.sequences
        Time Complexity Analysis:
            There is only one loop which iterates at max M times in its worst case if we
            are to insert the longest sequence. Initialising the suffix trie or any other
            operations done all take O(1).

        Aux Space Complexity:
            O(M) worse case space complexity, where M = longest sequence in self.sequences
        Aux Space Complexity Analysis:
            Achieved when the longest sequence M is inserted taking up M space
        '''
        sequence = self.sequences[sequence_index] 
        node = self.root
        base = sequence[start_index] # Use this first node to get the path from the nodes in its children
        for i in range(start_index, len(sequence)):
            diff = sequence[i] - base
            child_index = diff + self.max_diff # Add max_diff to ensure child_index is in index range
            # Check if child node exists
            if node.children[child_index] is None:
                # If node doesn't exist, create it then update node_sequences
                node.children[child_index] = SuffixTrieNode() # Assign new node_id to it
            # Move to child node
            node = node.children[child_index]
            # Increment the sequence count for this node if it doesn't include this sequence
            if node.sequence_last_seen != sequence_index:
                node.sequence_count += 1
                node.first_index_in_substring = start_index
                node.sequence_index = sequence_index
                node.sequence_last_seen = sequence_index

    def precompute_most_freq_paths(self) -> None:
        '''
        Function description:
            Precomputes the most frequent patterns for all k storing the
            first index in substring and sequence index for each k

        Args:
            None

        Returns:
            None

        Time Complexity:
            @See self.precompute_most_freq_paths_aux
        Time Complexity Analysis:
            @See self.precompute_most_freq_paths_aux

        Aux Space Complexity:
            @See self.precompute_most_freq_paths_aux    
        Aux Space Complexity Analysis:
            @See self.precompute_most_freq_paths_aux
        '''
        self.precompute_most_freq_paths_aux(self.root, [])

    def precompute_most_freq_paths_aux(self, node:SuffixTrieNode, path):
        '''
        Function Description:
            Auxilliary/Helper function for precompute_most_freq_paths. Works by using a 
            DFS starting from the root node then traverses down its children until all
            children nodes are seen. In the meantime, the count of the most frequent
            substring is stored for each k

        Args:
            node (SuffixTrieNode) : The nodes DFS will traverse
            path                  : The path DFS takes to reach all nodes (the path can serve as the interval)

        Returns:
            None

        Time Complexity:
            O(NM^2) worse case space complexity, where N = number of sequences and 
                M = max length of a subsequence in N
        Time Complexity Analysis:
            The suffix trie has worse case space complexity of O(NM^2) nodes. Using DFS to traverse O(NM^2) results
            in O(NM^2) time. As the for loop is always run constantly, the time complexity is fixed to O(NM^2)

        Aux Space Complexity:
            O(1) worse case space complexity
        Aux Space Complexity Analysis:
            This is because the space path takes up is constant

        '''
        TOTAL_CHILDREN = 51 # The longest path to a leaf in the suffix trie is 51
        path_length = len(path)
        # Check that path_length is 2 or more and we only worry about doubled sequence count or more
        if path_length >= 2 and node.sequence_count >= 2:
            # Only update if current count is greater
            self.best_count_per_k[path_length] = max(self.best_count_per_k[path_length], node.sequence_count)
            # Update most freq substring for path_length k
            if self.best_count_per_k[path_length] == node.sequence_count:
                self.most_freq_substring_per_k[path_length] = (node.first_index_in_substring, node.sequence_index)
        # Traverse through the children of each node
        for i in range(TOTAL_CHILDREN):
            child_node = node.children[i]
            if child_node is not None:
                path.append(i)
                self.precompute_most_freq_paths_aux(child_node, path)
                path.pop()
    
    def get_frequent_pattern(self, k:int) -> list[str]:
        '''
        Function Description:
            Gets the most frequent pattern after all the preprocessing is done and returns it

        Approach Description:
            I converted each of the sequences into numeric format consisting of numbers 0,1,2 ... 25 
            representing the alphabet a,b,c ... z. The reason in doing this was ton handle transpositions
            where aaa was equivalent to bbb. 

            I then stored all the sequences with numerical formatting into a suffix trie and not a prefix trie.
            If I used a prefix trie, I would only see repeated prefixes and therefore, the suffix trie was perfect
            for this scenario as was the perfect application for most common substring problems. After inserting all
            the nodes to the suffix trie, I included a count and substring data to each node to get it ready for the 
            DFS search.

            Sticking to the assignments strict time and space complexities. I built the tree in a way that would allow
            searching to stay within that strict O(NM^2) time complexity bound. In the DFS, I traversed through every 
            child node starting from the top then any duplicate substrings in their numeric form would count as repeating
            so you'd increment their count and at the end store the k values with the biggest count for the most common 
            substrings.

            In doing this, I managed to keep the complexity to get the most frequent pattern for k strictly bounded by O(k)
            due to the fast search up speed in lists. As a result, once the preprocessing was done, I disconnected the suffix
            tree so when the Analyser object is called, the O(NM^2) space is gone and can access the most frequent pattern per
            k in O(k) time

        Args:
            k (int) : the substring length of the most frequent pattern to return

        Returns:
            most frequent pattern (list) of length k

        Time Complexity: 
            O(k) worst case time complexity, where k = k length of a substring of a sequence
                in self.sequences
        Time Complexity Analysis:
            Checking if k is in the correct range takes O(1) time, then retrieving the most freq
            pattern for k via a list takes O(1). Then finally, the for loop loops through from 
            start_index to start_index + k with a difference of k. This results in the loop 
            running k times which describes the worst case time complexity O(k)

        Aux Space Complexity:
            O(k) worse case space complexity, where k length of a substring of a sequence
        Aux Space Complexity Analysis:
            The pattern is of size k which takes up k space
        '''
        # Check if k not in required range 2 <= k <= M
        if k < 2 or k > self.M:
            return []

        start_index, sequence_index = self.most_freq_substring_per_k[k]
        
        # Revert numerical substring back into character format
        sequence = self.sequences[sequence_index]
        pattern = []
        for i in range(start_index, start_index + k):
            pattern.append(chr(sequence[i] + ord('a')))
        
        return pattern


