import numpy as np

import Node2d
import pandas as pd

class Map2d:

    def __init__(self, size_x, size_y):

        self.size_x = size_x
        self.size_y = size_y
        self.node_list = [[0 for _ in range(size_y)] for _ in range(size_x)]
        self.entrance_location = [0,0]
        self.entrance_list = []
        self.cashier_list = []
    def make_map(self, file):
        try:
            df = pd.read_excel(file, header=None)

        except OSError as e:
            print(e)
            return -1

        for i in range(self.size_y):

            s = []
            for j in range(self.size_x):
                x_pos = j
                y_pos = self.size_y - i - 1

                value = df.iloc[i, j]

                s.append(value)
                new_node = None

                if value >= 0:
                    new_node = Node2d.Node2d(x_pos, y_pos, Node2d.types[value])

                    if new_node.node_type == 'ENTRANCE':

                        self.entrance_list.append(new_node)

                    if new_node.node_type == 'CASHIER':
                        self.cashier_list.append(new_node)


                else:
                    new_node = Node2d.Node2d(x_pos, y_pos, Node2d.types[0])
                    # print(Node2d.types[0])


                self.node_list[x_pos][y_pos] = new_node
            # print(i, s)








