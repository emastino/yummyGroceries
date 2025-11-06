from Map2d import Map2d
from AStar import AStar
from Graphics import Graphics

from itertools import chain, permutations

def get_all_ordered_combinations(data_list):
    """
    Generates all ordered combinations (permutations of all possible lengths)
    from a given list.

    Args:
        data_list: The input list of elements.

    Returns:
        A list of tuples, where each tuple represents an ordered combination.
    """
    all_combinations = []

        # permutations(data_list, r) generates all permutations of length r
        # chain.from_iterable flattens the list of iterators into a single iterator
    all_combinations.extend(list(permutations(data_list, len(data_list) )))
    return list(all_combinations)



map_object = Map2d(52,26)
map_object.make_map('../maps/map.xlsx')

shopping_list = [
                ['Chicken', [28, 24]],
                ['Pancetta', [2, 4]],
                ['Sponges', [26, 10]],
                ['Onions', [48, 21]],
                ['Rice', [40, 12]],
                ['Milk', [3, 25]]
               ]

number_of_items = len(shopping_list)
number_of_entrances = len(map_object.entrance_list)
number_of_cashiers = len(map_object.cashier_list)

shopping_optimization_matrix_dim = number_of_items + number_of_entrances
cashier_optimization_matrix_dim = number_of_items + number_of_cashiers

# Initialize the closed list (visited cells)
shopping_optimization_matrix = [[None for _ in range(shopping_optimization_matrix_dim)] for _ in range(shopping_optimization_matrix_dim)]


for i in range(shopping_optimization_matrix_dim):

    for j in range(shopping_optimization_matrix_dim):

        if j > i:
            debug_string = ""
            source = []
            destination = shopping_list[j-1][1]

            if i == 0:
                debug_string = "Entrance to " + shopping_list[j-1][0]
                source = map_object.entrance_list[0].location

            else:
                debug_string = shopping_list[i-1][0] + " to " + shopping_list[j-1][0]
                source = shopping_list[i-1][1]

            a_star_solver = AStar(map_object, source, destination)
            shopping_optimization_matrix[i][j] = a_star_solver.solve()
            # print(shopping_optimization_matrix[i][j])
            # print("\n\n")

        if i == j:
            continue

        if i > j:
            shopping_optimization_matrix[i][j] = shopping_optimization_matrix[j][i]


print(shopping_optimization_matrix)
# Find Shortest Route through all points
shopping_list_indexes = list(range(1, len(shopping_list)+1))

results = get_all_ordered_combinations(shopping_list_indexes)

shortest_route = [float("inf"), []]
for result in results:
    route_length_temp = 0
    path_temp = []

    for j in range(len(result)):

        if j == 0:

            index_x = 0
            index_y = result[j]

            point_to_point_distance = shopping_optimization_matrix[index_x][index_y][1][0]

            route_length_temp = route_length_temp + point_to_point_distance

            path_temp.append([index_x,index_y])
        else:
            index_x = result[j-1]
            index_y = result[j]

            point_to_point_distance = shopping_optimization_matrix[index_x][index_y][1][0]

            route_length_temp = route_length_temp + point_to_point_distance

            path_temp.append([index_x,index_y])


    if route_length_temp < shortest_route[0]:

        shortest_route[0] = route_length_temp
        shortest_route[1] = path_temp
        print(shortest_route)


# print(shortest_route)


#
G = Graphics(map_object, shopping_list, 20)

G.build_map(shortest_route[1])



