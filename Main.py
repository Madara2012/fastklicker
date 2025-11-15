import pygame
import random
import time
pygame.font.init()
mw = pygame.display.set_mode(
    (500, 500)
)
BLUE = (100, 100, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
clock = pygame.time.Clock()
mw.fill(BLUE)

class Area():
    def __init__(self, x, y, widh, height, color):
        self.rect = pygame. Rect(x, y, widh, height)
        self.color = color
    def set_color(self, new_color):
        self.color = new_color
    def fill(self):
        pygame.draw.rect(mw, self.color, self.rect)
    def outline(self, frame_color, thickeness):
        pygame.draw.rect(mw, frame_color, self.rect, thickeness)
class Label(Area):
    def set_text(self, text, font_size=12, text_color=(0,0,0)):
        self.text_image = pygame.font.Font(None, font_size).render(text, True, text_color)
    def draw(self, shift_x=0, shift_y=0):
        self.fill()
        mw.blit(self.text_image,(self.rect.x+shift_x, self.rect.y+shift_y))

card_points = Label(0, 0, 200, 100, BLUE)
card_points.set_text('Очки: 0', 30)
card_time = Label(350, 0, 200, 100,BLUE)
card_time.set_text('Время: 0:0',30)

x = 70
cards = list()
for i in range(4):
    card = Label(x, 150, 70, 100, YELLOW)
    card.outline(GREEN, 15)
    card.set_text('Click', 30)
    cards.append(card)
    x += 100
wait = 0
points = 0
start_time = time.time()
while True:
    card_points.set_text('Очки: '+ str(points), 30)
    card_points.draw(20, 20)
    card_time.set_text('Время:'+ str(round(time.time() - start_time)), 30)
    card_time.draw(20,20)
    event = pygame.event.wait()
    if event.type == pygame.QUIT:
            break
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        x,y = event.pos
        for i in range(4):
            if cards[i].rect.collidepoint(x,y):
                if i == click:
                    cards[i].set_color(GREEN)
                    points += 1
                else:
                    cards[i].set_color(RED)
                    points -= 1
                cards[i].fill()
                print(points)
    if wait == 0:
        click = random.randint(0, 3)
        for i in range(4):
            cards[i].set_color(YELLOW)
            if click == i:
                cards[i].draw(10,30)
            else:
                cards[i].fill()
            cards[i].outline(GREEN, 10)
        wait = 20
    else:
        wait -=1
    
    pygame.display.update()
    clock.tick(40)
    ghytk