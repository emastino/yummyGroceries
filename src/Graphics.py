import pygame
from pygame import font

pygame.font.init()


class Graphics:
    # Define colors
    BLACK = (250, 250, 250)
    RED = (150, 50, 50)
    GREEN = (50, 150, 50)
    BLUE = (50, 50, 150)
    GREY = (100, 100, 100)
    BACK_GROUND = (150, 150, 150)
    WHITE = (255, 255, 255)
    GROCERY_COLOR = (150,200,60)
    border_thickness = 1

    def __init__(self, map_object, shopping_list, cell_pix_dim):

        self.shopping_list = shopping_list
        self.map_object = map_object
        self.cell_pix_dim = cell_pix_dim
        # Set up the screen
        self.screen_width = cell_pix_dim * map_object.size_x
        self.screen_height = cell_pix_dim * map_object.size_y



        # Initialize Pygame
        pygame.init()
        pygame.font.init()
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Super Market Map")


    def build_map(self, way_point_order):

        # Game loop
        running = True

        # Fill the background
        self.screen.fill(self.BACK_GROUND)

        # Draw the square
        for i in range(self.map_object.size_x):

            for j in range(self.map_object.size_y):
                i_transform = i
                j_transform = (self.map_object.size_y - j - 1)
                tile_color = self.tile_color(self.map_object.node_list[i][j])
                border_width = 0
                if tile_color == self.GREY:
                    border_width = 1

                # Make a background color
                pygame.draw.rect(self.screen,
                                 self.BLACK,
                                 (self.cell_pix_dim * i_transform,
                                  self.cell_pix_dim * j_transform,
                                  self.cell_pix_dim,
                                  self.cell_pix_dim),
                                 border_width)

                # Give tile its actual color
                pygame.draw.rect(self.screen,
                                 tile_color,
                                 (self.cell_pix_dim * i_transform,
                                  self.cell_pix_dim * j_transform,
                                  self.cell_pix_dim - self.border_thickness,
                                  self.cell_pix_dim - self.border_thickness),
                                 border_width)

        self.plot_groceries()

        self.plot_way_points(way_point_order)

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            for event in pygame.event.get():
                pygame.display.flip()

        # Quit Pygame
        pygame.quit()

    def tile_color(self, node):

        if node.node_type == 'OBSTACLE':
            return self.RED

        if node.node_type == 'ENTRANCE':
            return self.GREEN

        if node.node_type == 'CASHIER':
            return self.BLUE

        if node.node_type == 'OPEN':
            return self.GREY

        return self.WHITE

    def plot_groceries(self):

        number_of_shopping_list_items = len(self.shopping_list)

        for k in range(number_of_shopping_list_items):


            i_transform = self.shopping_list[k][1][0]
            j_transform = (self.map_object.size_y - self.shopping_list[k][1][1] - 1)
            pygame.draw.rect(self.screen,
                             self.GROCERY_COLOR,
                             (self.cell_pix_dim * i_transform,
                              self.cell_pix_dim * j_transform,
                              self.cell_pix_dim - self.border_thickness,
                              self.cell_pix_dim - self.border_thickness),
                             0)

    def plot_way_points(self, way_point_order):



        for k in range(len(way_point_order)):
            font = pygame.font.SysFont('Arial', 20)
            text_surface = font.render(str(k+1), True, self.BLACK)


            i_transform = self.shopping_list[k][1][0]
            j_transform = (self.map_object.size_y - self.shopping_list[k][1][1] - 1)

            i = self.cell_pix_dim * i_transform
            j = self.cell_pix_dim * j_transform

            self.screen.blit(text_surface, (i, j))  # Blit the text at (50, 150)
