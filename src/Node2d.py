import math

types = {1:'OBSTACLE', 2: 'ENTRANCE', 3: 'CASHIER', 0: 'OPEN'}

class Node2d:
    parent_node = None
    def __init__(self, x_pos, y_pos, node_type):
        self.x = x_pos
        self.y = y_pos
        self.location = [x_pos, y_pos]
        self.node_type = node_type




