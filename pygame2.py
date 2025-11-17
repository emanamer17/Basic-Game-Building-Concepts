import pygame
pygame.init()
screen = pygame.display.set_mode((400,300))
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.rect(screen,(0, 125, 255), pygame.Rect(30, 30, 60 ,60))
    pygame.display.flip()
    import pygame
    def main():
        pygame.init()
        screen_width, screen_height = 500, 500
        screen = pygame.display.set_mode((screen_width, screen_height))
        pygame.display.set_caption('color changing sprite')
        colors = {
            'red' : pygame.color('red'),
            'green' : pygame.color('green'),
            'blue' : pygame.color('blue'),
            'pink' : pygame.color('pink'),
            'purple' : pygame.color('purple'),
        }
        current_colour = colors['blue']
        x, y = 30,30
        sprite_width, sprite_height = 60, 60
        clock = pygame.time.Clock()
        done = False
        while not done:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    done = True
            pressed = pygame.key.get_pressed()
            if pressed[pygame.K_LEFT]: x -= 3
            if pressed[pygame.K_RIGHT]: x = 3
            if pressed[pygame.K_UP]: y -= 3
            if pressed[pygame.K_DOWN]: y += 3
            x = min(max(0, x), screen_width - sprite_width)
            y = min(max(0, y), screen_height - sprite_height)
            if x == 0: current_colour = colors['red']
            elif x == screen_width - sprite_width:
                current_colour = colors['pink']
                