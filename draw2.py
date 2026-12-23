import pygame as pg
from math import sqrt

def main():

    width = 600
    height = 400

    p_interp_delta = 100
    p_interp_density_coefficient = 100

    bckgnd = pg.image.load("driver.png")
    brush = pg.image.load("air_brush.png")

    width = bckgnd.get_width()
    height = bckgnd.get_height()

    sprites = []

    pg.init()
    screen = pg.display.set_mode((width, height))
    clock = pg.time.Clock()
    running = True


    has_backgnd = False
    interp_on = False

    while running:
        for event in pg.event.get():

            match event.type:
                case pg.QUIT:
                    running = False

                case pg.KEYDOWN:
                    match event.key:
                        case pg.K_i:
                            #toggle interpolation
                            interp_on = not interp_on

                            print(f"interpolation = {interp_on}")
                        case _:
                            pass

                case _:
                    pass

        screen.fill("white")

        if has_backgnd:
            screen.blit(bckgnd, (0, 0))

        pos_i = pg.mouse.get_pos()

        if pg.mouse.get_pressed()[0] == True:
            pos = pg.mouse.get_pos()

            if interp_on:
                delta_x = pos[0] - pos_i[0]
                delta_y = pos[1] - pos_i[1]

                if delta_x**2 + delta_y**2 >= p_interp_delta**2:

                    p_interp_density = p_interp_density_coefficient * (delta_x * delta_y)

                    x = pos_i[0]
                    y = pos_i[1]

                    x_f = x + delta_x
                    y_f = y + delta_y

                    x_d = delta_x / p_interp_density
                    y_d = delta_y / p_interp_density

                    while x < delta_x:
                        sprites.append((brush, (x, y)))
                        x = x + x_d

            pos = (pos[0] - brush.get_width() // 2, pos[1] - brush.get_height() // 2)

            screen.blit(brush, pos)

            sprites.append((brush, pos))

        for sp in sprites:
            screen.blit(sp[0], sp[1])

        pg.display.flip()

        clock.tick(280)

    pg.quit()

main()