import pygame
from os.path import join

from random import randint , uniform


class player(pygame.sprite.Sprite):
    def __init__(self , groups):
        super().__init__(groups)

        self.image = pygame.image.load(join('image\player.png')).convert_alpha()
        self.rect = self.image.get_frect(center = (WINDOW_WIDTH /2, WINDOW_HEIGHT /2))
        self.direction = pygame.Vector2()
        self.speed = 800

        #cooldown 
        self.can_shoot = True
        self.laser_shoot_time = 0
        self.cooldown_duration = 400
    def laser_timer(self):
        if not self.can_shoot:
             current_time = pygame.time.get_ticks()
             if current_time - self.laser_shoot_time >= self.cooldown_duration:
                  self.can_shoot = True      
        
        
        #mask
        self.mask = pygame.mask.from_surface(self.image)
        

    def update(self , dt):
        keys = pygame.key.get_pressed()
        self.direction.x = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
        self.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])
        self.direction =self.direction.normalize() if self.direction else self.direction

        self.rect.center += self.direction * self.speed * dt

        recent_keys = pygame.key.get_just_pressed()
        if recent_keys[pygame.K_SPACE] and self.can_shoot:
                laser_instance= Laser(laser_surf , self.rect.midtop, (all_sprites, laser_sprites)) 
                self.can_shoot = False
                self.laser_shoot_time = pygame.time.get_ticks()
        self.laser_timer()
        
class Star(pygame.sprite.Sprite):
     def __init__(self, groups, surf):
          super().__init__(groups)
          self.image = surf
          self.rect = self.image.get_frect(center = (randint(0, WINDOW_WIDTH),randint(0, WINDOW_HEIGHT)))
          
class Laser(pygame.sprite.Sprite):
     def __init__(self, surf, pos,  groups):
          super().__init__(groups)
          self.image = surf
          self.rect = self.image.get_frect(midbottom = pos)
          

     def update(self, dt):
          self.rect.centery -= 400 * dt
          if self.rect.bottom < 0:
               self.kill()

class metero(pygame.sprite.Sprite):
     
     
     def __init__(self, surf, pos, groups):
           super().__init__(groups)
           self.original_surf = surf
           self.image = surf 
           self.rect = self.image.get_frect(center = pos)
           self.start_time = pygame.time.get_ticks()
           self.lifetime = 2000
           self.direction = pygame.Vector2(uniform(-0.5, 0.5),1)
           self.speed = randint(400,500)
           self.rotation_speed = randint(40,60)
           self.rotation = 0
     def update(self ,dt):
          self.rect.center += self.direction * self.speed * dt
          if pygame.time.get_ticks() - self.start_time >= self.lifetime:
               self.kill()
          self.rotation += self.rotation_speed * dt    
          self.image = pygame.transform.rotozoom(self.original_surf, self.rotation, 1)
          self.rect = self.image.get_frect(center = self.rect.center)

class AnimatedExplosion(pygame.sprite.Sprite):
     def __init__(self, frames, pos, groups):
          super().__init__(groups)
          self.frames = frames
          self.frames_index = 0
          self.image = self.frames[self.frames_index]
          self.rect = self.image.get_frect(center = pos)

     def update(self, dt):
          self.frames_index += 20 * dt
          self.image = self.frames[int(self.frames_index) % len(self.frames)]
          
def collision():
       global running


       collision_spirties =  pygame.sprite.spritecollide(player, meteor_sprites, True, pygame.sprite.collide_mask)
       if collision_spirties: 
           running =False 

       for laser in laser_sprites:
         pygame.sprite.spritecollide(laser, meteor_sprites, True)
         if collision_spirties:
              laser.kill()
              AnimatedExplosion(explosion_frames, laser.rect.midtop, all_sprites)
def display_score():
     # if collision:
     #      running = True

     current_time = pygame.time.get_ticks() // 100
     text_surf = font.render(str(current_time), True ,(240,240,240))
     text_rect = text_surf.get_frect(midbottom = (WINDOW_WIDTH / 2, WINDOW_HEIGHT - 50))
     display_surface.blit(text_surf, text_rect)
     pygame.draw.rect(display_surface , (240,240,240), text_rect.inflate(20,10).move(0,-8) , 5,10 )
     

# class collide(pygame.sprite.Sprite.co)     
#general setup 
pygame.init()
WINDOW_WIDTH, WINDOW_HEIGHT = 1020,620
display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('Space Shooter')
running = True
clock = pygame.time.Clock()

# #plain surface
# surf = pygame.Surface((100, 200))
# surf.fill('orange')
# x=100


# sprites
all_sprites = pygame.sprite.Group()
meteor_sprites =pygame.sprite.Group()
laser_sprites =pygame.sprite.Group()
star_surf = pygame.image.load(join('image/star.png')).convert_alpha()
for i in range(20):
     Star(all_sprites, star_surf)
player = player(all_sprites)
print(star_surf)

#importing image

# player_surf = pygame.image.load(join('project/image\player.png')).convert_alpha()
# player_rect = player_surf.get_frect(center = (WINDOW_WIDTH /2, WINDOW_HEIGHT /2))
# player_direction = pygame.math.Vector2(0,0)
# player_speed = 300

meteor_surf = pygame.image.load(join('image/meteor.png')).convert_alpha()
# meteor_rect = meteor_surf.get_frect(center = (WINDOW_WIDTH /2, WINDOW_HEIGHT /2))

laser_surf = pygame.image.load(join('image/laser.png')).convert_alpha()
# laser_rect = laser_surf.get_frect(bottomleft = (20,WINDOW_HEIGHT -20))
font =pygame.font.Font(join('image/Oxanium-Bold.ttf'),40)
explosion_frames = [pygame.image.load(join('image/explosion', f'{i}.png')).convert_alpha() for i in range(21)]
# print(explosion_frames)

#custom events --> meteor event
meteor_event = pygame.event.custom_type()
pygame.time.set_timer(meteor_event, 600 )
 

# test_rect = pygame.FRect(0,0,300,600)

while running:
    dt = clock.tick() / 1000
    
    #event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == meteor_event:
             x, y  = randint(0, WINDOW_WIDTH), randint(-200, -100)
             metero(meteor_surf ,[x,y], (all_sprites, meteor_sprites) )
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
        #      print(1)
        # if event.type == pygame.MOUSEMOTION:
        #      player_rect.center  = event.pos


    #update
    all_sprites.update(dt)
    collision()

    
    #draw the game        
    display_surface.fill('#3a2e3f')
   
    

    #player movement
    # if player_rect.bottom >= WINDOW_HEIGHT or player_rect.top <= 0:
    #         player_direction.y *= -1
    # if player_rect.right >= WINDOW_HEIGHT or player_rect.left <= 0:
    #         player_direction.x *= -1
    # player_rect.center += player_direction * player_speed * dt
    # display_surface.blit(player_surf, player_rect)
    
    # # test collision
    # print(player.rect.colliderect((test_rect)))

    display_score()
    all_sprites.draw(display_surface)

    #draw test
    # pygame.draw.line(display_surface, 'red', (0,0), player.rect, 10,10)

    pygame.display.update()


pygame.quit()