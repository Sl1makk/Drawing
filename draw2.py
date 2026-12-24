import pygame as pg
from math import sqrt

def interpolate(brush, pos_i, pos, p_delta, p_density) -> []:

    ret_value = []

    delta_x = pos[0] - pos_i[0]
    delta_y = pos[1] - pos_i[1]

    # check if the magnitude of displacement is greater than p_delta
    if delta_x**2 + delta_y**2 > p_delta**2:
        print("INTERP")
        x = pos_i[0]
        y = pos_i[1]

        x_increment = delta_x / p_density
        y_increment = delta_y / p_density

        x_end = x + delta_x

        while x < x_end:
            ret_value.append((brush, (x, y)))

            x = x + x_increment
            y = y + y_increment
    else:
        return

    return ret_value

def main():

    # initial setup
    width = 1000
    height = 700

    p_interp_delta = 2
    p_interp_density_coefficient = 2

    bckgnd = pg.image.load("driver.png")
    brush = pg.image.load("air_brush.png")

    has_backgnd = False
    interp_on = False

    if has_backgnd:
        width = bckgnd.get_width()
        height = bckgnd.get_height()

    sprites = []

    pg.init()
    screen = pg.display.set_mode((width, height))
    clock = pg.time.Clock()
    running = True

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

            pos = (pos[0] - brush.get_width() // 2, pos[1] - brush.get_height() // 2)

            if interp_on:
                result = interpolate(
                            brush,
                            pos_i,
                            pos,
                            p_interp_delta,
                            p_interp_density_coefficient
                        )

                if result != None:
                    sprites.extend(result)

            sprites.append((brush, pos))

            pos_i = pos

        # draw sprites
        for sp in sprites:
            screen.blit(sp[0], sp[1])

        # present
        pg.display.flip()

        clock.tick(280)

    # cleanup
    pg.quit()

main()