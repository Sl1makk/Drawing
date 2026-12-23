from PIL import Image
import pygame
import array

image1 = Image.open("michae;.jpg")

box = (0, 0, 20, 20)

region = image1.crop(box)
raw_data = list()

image1.paste(region, (50, 50))
for i in image1.get_flattened_data():
    raw_data += list(i)

buffer = bytes(raw_data)

width = 600
height = 400
fmt = image1.mode

pygame.init()
screen = pygame.display.set_mode((600, 400))
clock = pygame.time.Clock()
running = True

image_size = (image1.width, image1.height)

image = pygame.image.frombuffer(buffer, image_size, "RGB")

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("purple")

    screen.blit(image, (0, 0))

    x: int = 0

    while x < 100:
        raw_data = []

        image1 = image1.point(lambda b: b + 1)

        for i in image1.get_flattened_data():
            raw_data += list(i)

        x += 1

    buffer = bytes(raw_data)

    print(len(buffer))
    print(image_size[0] * image_size[1] * 3)
    image = pygame.image.frombuffer(buffer, image_size, "RGB")

    pygame.display.flip()

    clock.tick(60)

pygame.quit()