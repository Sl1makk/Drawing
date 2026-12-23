import pygame as pg
from math import sqrt

def interpolate(brush, pos_i, pos, p_delta, p_density) -> []:

    val = []

    delta_x = pos[0] - pos_i[0]
    delta_y = pos[1] - pos_i[1]

    # check if the magnitude of displacement is greater than p_delta
    if delta_x**2 + delta_y**2 > p_delta**2:
        x = pos_i[0]
        y = pos_i[0]

        x_increment = delta_x / p_density
        y_increment = delta_y / p_density

        while x < x + delta_x:

            val.append((brush, (x, y)))

            x = x + x_increment
            y = y + y_increment

    return val

def main():

    # initial setup
    width = 600
    height = 400

    p_interp_delta = 100
    p_interp_density_coefficient = 2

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

    pos_i = pg.mouse.get_pos()

    # main loop
    while running:
        # process events
        for event in pg.event.get():
            match event.type:
                case pg.QUIT:
                    running = False

                case pg.KEYDOWN:
                    match event.key:
                        case pg.K_i:
                            #toggle "interpolation"
                            interp_on = not interp_on

                            print(f"interpolation = {interp_on}")
                        case _:
                            pass

                case _:
                    pass

        screen.fill("white")

        if has_backgnd:
            screen.blit(bckgnd, (0, 0))

        # handle mouse press
        if pg.mouse.get_pressed()[0] == True:
            pos = pg.mouse.get_pos()

            if interp_on:
                sprites.extend(
                    interpolate(
                        brush,
                        pos_i,
                        pos,
                        p_interp_delta,
                        p_interp_density_coefficient
                    )
                )

            pos_i = pg.mouse.get_pos()

            pos = (pos[0] - brush.get_width() // 2, pos[1] - brush.get_height() // 2)

            screen.blit(brush, pos)

            sprites.append((brush, pos))

        # draw sprites
        for sp in sprites:
            screen.blit(sp[0], sp[1])

        # present
        pg.display.flip()

        clock.tick(280)

    # cleanup
    pg.quit()

main()