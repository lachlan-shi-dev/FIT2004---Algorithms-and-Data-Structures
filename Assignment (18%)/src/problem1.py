import heapq
import math

def build_adjacency_list(edges:list[tuple], L:int) -> list[list[tuple]]:
    '''
    Function Description:
        Builds an adjacency list where each node is the index of the list and stores its neighbours as values

    Args:
        edges (list) : The edges connecting u -> v to create the adj list
        L (int)             : The number of nodes in the adj list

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

    



        
    

    



                

