import math
import heapq


# Define the Cell class
class Cell:
    def __init__(self):
        self.parent_i = 0  # Parent cell's row index
        self.parent_j = 0  # Parent cell's column index
        self.f = float('inf')  # Total cost of the cell (g + h)
        self.g = float('inf')  # Cost from start to this cell
        self.h = 0  # Heuristic cost from this cell to destination
class AStar:

    def __init__(self, map2d, source, destination):

        self.map2d = map2d
        self.source = source
        self.destination = destination

        if not self.is_valid(source):

            raise ValueError("Source Not Valid...")

        if not self.is_valid(destination):

            raise ValueError("Destination Not Valid...")


        self.found_destination = False

    def is_valid(self, location):

        if not self.is_in_map(location):
            # print("Location Not in Map")
            return False

        if self.source == self.destination:
            # print("Destination is at Source")
            return False

        if self.location_is_obstacle(location):
            # print("Location Chosen on Obstacle")
            return False

        return True

    def is_in_map(self, location): # location as a list [x, y]

        if (location[0] >= self.map2d.size_x) or (location[0] < 0):

            return False

        if (location[1] >= self.map2d.size_y) or (location[1] < 0):

            return False

        return True

    def location_is_obstacle(self, location): # location as a list [x, y]
        return self.map2d.node_list[location[0]][location[1]].node_type == 'OBSTACLE'

    def calculate_h_value(self, location):
        # I want to make it so that you can choose between manhattan or euclidean distance p
        return ((location[0] - self.destination[0]) ** 2 + (location[1] - self.destination[1]) ** 2) ** 0.5

    # Trace the path from source to destination
    def trace_path(self, cell_details, dest):
        # print("The Path is ")
        path = []
        row = dest[0]
        col = dest[1]

        path_distance = 0
        # Trace the path from destination to source using parent cells
        while not (cell_details[row][col].parent_i == row and cell_details[row][col].parent_j == col):
            path.append((row, col))
            temp_row = cell_details[row][col].parent_i
            temp_col = cell_details[row][col].parent_j
            path_distance = path_distance + math.sqrt((row-temp_row)**2 + (col-temp_col)**2)
            row = temp_row
            col = temp_col

        # Add the source cell to the path
        path.append((row, col))
        # Reverse the path to get the path from source to destination
        path.reverse()

        return (path_distance, path)

        # # Print the path
        # for i in path:
        #     print("->", i, end=" ")
        # print()
    def solve(self):
        COL = self.map2d.size_y
        ROW = self.map2d.size_x

        # Initialize the closed list (visited cells)
        closed_list = [[False for _ in range(COL)] for _ in range(ROW)]
        # Initialize the details of each cell
        cell_details = [[Cell() for _ in range(COL)] for _ in range(ROW)]

        # Initialize the start cell details
        i = self.source[0]
        j = self.source[1]
        cell_details[i][j].f = 0
        cell_details[i][j].g = 0
        cell_details[i][j].h = 0
        cell_details[i][j].parent_i = i
        cell_details[i][j].parent_j = j

        # Initialize the open list (cells to be visited) with the start cell
        open_list = []
        heapq.heappush(open_list, (0.0, i, j))

        # Initialize the flag for whether destination is found
        found_dest = False

        # Main loop of A* search algorithm
        while len(open_list) > 0:
            # Pop the cell with the smallest f value from the open list
            p = heapq.heappop(open_list)

            # Mark the cell as visited
            i = p[1]
            j = p[2]
            closed_list[i][j] = True

            # For each direction, check the successors
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
            # print(i, j)
            for dire in directions:
                new_i = i + dire[0]
                new_j = j + dire[1]

                # If the successor is valid, unblocked, and not visited
                if self.is_valid([new_i, new_j]) and (not self.location_is_obstacle([new_i, new_j])) and (not closed_list[new_i][new_j]):
                    # If the successor is the destination

                    if [new_i, new_j] == self.destination:
                        # Set the parent of the destination cell
                        cell_details[new_i][new_j].parent_i = i
                        cell_details[new_i][new_j].parent_j = j
                        # print("The destination cell is found")
                        # Trace and print the path from source to destination
                        self.trace_path(cell_details, self.destination)
                        found_dest = True
                        return 1, self.trace_path(cell_details, self.destination)
                    else:
                        # Calculate the new f, g, and h values
                        g_new = cell_details[i][j].g + 1.0
                        h_new = self.calculate_h_value([new_i, new_j])
                        f_new = g_new + h_new

                        # If the cell is not in the open list or the new f value is smaller
                        if cell_details[new_i][new_j].f == float('inf') or cell_details[new_i][new_j].f > f_new:
                            # Add the cell to the open list
                            heapq.heappush(open_list, (f_new, new_i, new_j))
                            # Update the cell details
                            cell_details[new_i][new_j].f = f_new
                            cell_details[new_i][new_j].g = g_new
                            cell_details[new_i][new_j].h = h_new
                            cell_details[new_i][new_j].parent_i = i
                            cell_details[new_i][new_j].parent_j = j

        # If the destination is not found after visiting all cells
        if not found_dest:
            # print("Failed to find the destination cell")
            return 0, float('inf'), [0,0]
