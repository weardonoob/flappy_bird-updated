import pygame, pyautogui, time, random, os


from pygame.locals import *
pygame.init()
pygame.mixer.init()
clock = pygame.time.Clock()

#mixer is for sounds
WIDTH, HEIGHT = pyautogui.size()
TITLE = "flappy_bird"
screen = pygame.display.set_mode((WIDTH,HEIGHT))
floor = pygame.transform.scale(pygame.image.load("floor_flappy_bird.png"),(WIDTH * 2,HEIGHT // 3))
bg = pygame.transform.scale(pygame.image.load("background_flappy_bird.png"),(WIDTH * 2,HEIGHT - HEIGHT // 3 +200))


scroll = 0
scroll_speed = 4
flying = False
game_over = False
pipe_gap = 300
frequency = 3500
last_pipe = pygame.time.get_ticks() - frequency
ground_scroll = 0
fps = 60

class Flappy(pygame.sprite.Sprite):
    def __init__(self):
       pygame.sprite.Sprite.__init__(self)
       self.images = []
       for i in range(3):
           self.images.append(pygame.image.load(f"flappy_bird{i+1}.png"))
       self.index = 0
       self.image = self.images[self.index]
       self.rect = self.image.get_rect()
       self.rect.center = (100, HEIGHT / 2)
       self.counter = 0
       self.velocity = 0
    def update(self):
       global flying, game_over
       if not flying and not game_over and pygame.mouse.get_pressed()[0]:
                    flying = True
       if flying:
            if pygame.mouse.get_pressed()[0]:
                 self.velocity = -10
            self.velocity += 1
            #  print(self.velocity, self.rect.y)
            if self.velocity > 8:
                self.velocity = 8
            if self.rect.y < HEIGHT * 2 / 3:
                self.rect.y += self.velocity
            self.counter+= 1
            if self.counter >= 6:
                self.counter = 0
                self.index += 1
        

            if self.index >= 3:
                self.index = 0
       self.image = self.images[self.index]
group1 = pygame.sprite.Group()
bird = Flappy()
group1.add(bird)

class Pipes(pygame.sprite.Sprite):
     def __init__(self, x,y,pos):
          super().__init__()
          self.image = pygame.image.load("pipe_flappy_bird.png")
          self.image = pygame.transform.scale(self.image,(80,HEIGHT))
          self.rect = self.image.get_rect()
          if pos == "top":
               self.image = pygame.transform.flip(self.image, False, True)
               self.rect.bottomleft = [x,y - pipe_gap // 2 ]
          if pos == "bottom":
               self.rect.topleft = [x, y + pipe_gap // 2]
     def update(self):
          self.rect.right-= scroll_speed
          if self.rect.right <= 0:
               self.kill()


group2 = pygame.sprite.Group()

          


while True:
    clock.tick(60)
   # print(pygame.time.Clock())
    screen.fill("black")
    screen.blit(bg,(scroll, 0))
    screen.blit(floor,(ground_scroll,HEIGHT * 2 / 3))
    scroll -= scroll_speed
    if scroll < -WIDTH / 2:
        scroll = 0
    bird.update()
    group1.draw(screen)
    group2.draw(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
  #  print(pygame.time.get_ticks())
    test =     pygame.time.get_ticks()
  #  print(test)
    if flying and not game_over:

         time_now = pygame.time.get_ticks()
         if time_now - last_pipe > frequency:
            #  print("hello there")
              pipe_height = random.randint(-150,150)
              bottom_pipe = Pipes(WIDTH - 100,HEIGHT // 2 +  pipe_height, "bottom")
              top_pipe = Pipes(WIDTH- 100, HEIGHT // 2 + pipe_height, "top")
              group2.add(bottom_pipe)
              group2.add(top_pipe)
              last_pipe = time_now
         group2.update()
         ground_scroll -= scroll_speed
       #  if abs(ground_scroll) > 35:
        #      ground_scroll = 0

              


    pygame.display.update()










