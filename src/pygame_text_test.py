import pygame

pygame.init()


screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Pygame Text Example")

white = (255, 255, 255)
black = (0, 0, 0)

font = pygame.font.SysFont('Arial', 15)
text_surface = font.render('1', True, black)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(white)  # Clear the screen with black
    screen.blit(text_surface, (50, 150)) # Blit the text at (50, 150)
    pygame.display.flip()

pygame.quit()