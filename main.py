
# Final Exercise : This is a very simple basic game , you have a robot 
# you can make it move in 4 directions , it can fire a bullet with mouse click ( left and right) to kill the monsters
# you have monsters or let's name them ghosts they can go through obstacles ( well they are ghosts)
# you must collect are the coins in order to go through the door !.
# very easy very simple , the goal is to implement what I learned. 
# Special thanks to all to teachers ! and whoever worked on Python Programming MOOC 2026 course ! Kiitos paljon !!

import pygame
class ProjectGame:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((640, 480)) # window size
        self.clock = pygame.time.Clock()    # the clock 
        self.game_font = pygame.font.SysFont("Arial", 15)  #fonts for the text in-game
        self.game_font_game_over = pygame.font.SysFont("Arial", 26) # font for the text that appears if you lose/win the game.

        self.load_images()  
        self.new_game()     
        self.main_loop()

    def load_images(self):
        # simple method to load the sprites.
        self.robot = pygame.image.load("robot.png")
        self.coin = pygame.image.load("coin.png")
        self.monster = pygame.image.load("monster.png")
        self.door = pygame.image.load("door.png")
    def new_game(self):
        # here I'm using all the variables that are needed for the game
        # also I'm using pygame.Rect which creates a collision box 
        self.x_robot = 320
        self.y_robot = 0
        self.velocity_robot = 3
        self.x_bullet = self.x_robot + self.robot.get_width() //2
        self.y_bullet = self.y_robot + self.robot.get_height()//2
        self.bullet_right = False
        self.bullet_left = False
        self.robot_right = False
        self.robot_left = False
        self.robot_up = False
        self.robot_down = False
        self.game_over = False
        self.win = False
        self.monsters = [pygame.Rect(40,320, self.monster.get_width(), self.monster.get_height()),
                    pygame.Rect(320,240, self.monster.get_width(), self.monster.get_height()),
                    pygame.Rect(580,360, self.monster.get_width(), self.monster.get_height()),          
                    ]
        self.monster_speed_x = [0, 1, 0]  # I need only the 2nd ghost to move horizontally
        self.monster_speed_y = [1,0,1]   # both 1st and 3rd ghosts move vertically

        self.coins = [pygame.Rect(240, 140, self.coin.get_width(), self.coin.get_height()),
                pygame.Rect(40, 440 - self.coin.get_height(), self.coin.get_width(), self.coin.get_height()),
                pygame.Rect(500, 400 - self.coin.get_height(), self.coin.get_width(), self.coin.get_height()),
                pygame.Rect(300, 360 - self.coin.get_height(), self.coin.get_width(), self.coin.get_height()),
                pygame.Rect(640 - self.coin.get_width(), 160, self.coin.get_width(), self.coin.get_height())]
        
        self.walls = [pygame.Rect(200,100,30,150),pygame.Rect(220,100,110,30),
                pygame.Rect(120,280,30,80),pygame.Rect(120,360,110,30),
                pygame.Rect(360,320,30,110),pygame.Rect(480,120,30,110),
                pygame.Rect(440,200,40,30),pygame.Rect(120,260,80,20)]
        
        self.door_wall = [pygame.Rect(560,0,20,120), pygame.Rect(580,100,60,20)]
        self.door_rect = pygame.Rect(640 - self.door.get_width(), 0, self.door.get_width(), self.door.get_height())

        self.counter = 5  #counter to keep track of coins.

    def check_events(self):
        # method for all the events (keyboard and mouse)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.robot_left = True
                if event.key == pygame.K_RIGHT:
                    self.robot_right = True
                if event.key == pygame.K_UP:
                    self.robot_up = True
                if event.key == pygame.K_DOWN:
                    self.robot_down = True
                if event.key == pygame.K_r:
                    self.new_game()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button ==pygame.BUTTON_LEFT:
                    self.bullet_left = True
                    self.x_bullet = self.x_robot
                    self.y_bullet = self.y_robot + self.robot.get_height()//2
                    self.bullet_right = False
                if event.button == pygame.BUTTON_RIGHT:
                   self.bullet_right = True
                   self.x_bullet = self.x_robot 
                   self.y_bullet = self.y_robot + self.robot.get_height()//2
                   self.bullet_left = False
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.robot_left = False
                if event.key == pygame.K_RIGHT:
                    self.robot_right = False
                if event.key == pygame.K_UP:
                    self.robot_up = False
                if event.key == pygame.K_DOWN:
                    self.robot_down = False
    def update(self):
        # this methods handles all the movements and collisions 
        # I'm using the built-in collision methods (collidelist and colliderect)

        if self.game_over == False and self.win == False:
            self.old_position_x = self.x_robot
            self.old_position_y = self.y_robot
            if self.bullet_right:
                self.x_bullet +=3
            if self.bullet_left:
                self.x_bullet -=3
            if  self.robot_right:
                self.x_robot+=self.velocity_robot
            if self.robot_left:
                self.x_robot-=self.velocity_robot
            if self.robot_up:
                self.y_robot-=self.velocity_robot
            if self.robot_down:
                self.y_robot+=self.velocity_robot
            if self.x_robot <=0 :
                self.x_robot =0
            if self.x_robot + self.robot.get_width()>=640:
                self.x_robot = 640 - self.robot.get_width()
            if self.y_robot<= 0:
                self.y_robot =0
        
            if self.y_robot + self.robot.get_height() >=440:
                self.y_robot = 440 - self.robot.get_height()
            self.robot_rect = pygame.Rect(self.x_robot, self.y_robot, self.robot.get_width(),self.robot.get_height())
            self.bullet_rect = pygame.Rect(self.x_bullet, self.y_bullet, 20, 5)
            if self.bullet_rect.collidelist(self.walls) != -1:  #collidelist returns an -1 if there isn't a collision (index)
                self.bullet_left = False
                self.bullet_right = False
        
            if self.bullet_rect.collidelist(self.door_wall) != -1:
                self.bullet_left = False
                self.bullet_right = False

            if self.robot_rect.collidelist(self.walls) != -1:
                self.x_robot = self.old_position_x
                self.y_robot = self.old_position_y

            if self.robot_rect.collidelist(self.door_wall) !=-1 and self.counter > 0: 
                self.x_robot = self.old_position_x
                self.y_robot = self.old_position_y 

            self.collected = self.robot_rect.collidelist(self.coins)

            if self.collected != -1 :
                    self.coins.pop(self.collected)
                    self.counter -=1
            self.monster_hit = self.bullet_rect.collidelist(self.monsters)

            if self.monster_hit != -1:
                self.monsters.pop(self.monster_hit)
                self.monster_speed_x.pop(self.monster_hit)
                self.monster_speed_y.pop(self.monster_hit)

            for i in range(len(self.monsters)):
                self.monsters[i].x += self.monster_speed_x[i]
                self.monsters[i].y += self.monster_speed_y[i]
                if self.monsters[i].y >= 380 or self.monsters[i].y <= 0:
                    self.monster_speed_y[i] *= -1
                if self.monsters[i].x >= 600 or self.monsters[i].x <= 0:
                    self.monster_speed_x[i] *= -1
            if self.robot_rect.collidelist(self.monsters) != -1:
                self.game_over = True
            if self.robot_rect.colliderect(self.door_rect) : # collidrect returns a bool.
                self.win = True
 

    def draw_window(self):

        self.window.fill((21,21,34))
        if self.bullet_left or self.bullet_right:
             pygame.draw.rect(self.window, (255, 0, 0), (self.x_bullet, self.y_bullet, 20, 5))
        for i in range(16):    # the window's width size is 640 , 640/40 = 16 
           pygame.draw.line(self.window, (40,40,80), (40*i, 0), (40*i, 440), 1)
        for i in range(12):   # same thing : 480 / 40 = 12.
            pygame.draw.line(self.window, (40,40,80), (0, 40*i), (640, 40*i), 1)
        
        for wall in self.walls:
            pygame.draw.rect(self.window,(237,125,26),wall)
        for wall in self.door_wall:
            if self.counter > 0:
               pygame.draw.rect(self.window,(87,87,87),wall)  
        for c in self.coins:
            self.window.blit(self.coin, (c.x,c.y))    #pygame.Rect have built-in .x , .y attributes
        for m in self.monsters:
            self.window.blit(self.monster,(m.x,m.y))

        text = self.game_font.render(f"Coins left : {self.counter} | Collect all the coins to open the door | use left/right click mouse to fire a bullet | R: restart", True, (50, 168, 82))

        self.window.blit(self.door,(640 - self.door.get_width(), 0))
        self.window.blit(self.robot,(self.x_robot,self.y_robot))
        self.window.blit(text,(40,440))
        if self.game_over:
            pygame.draw.rect(self.window, (20, 20, 40), (150, 180, 360, 80))
            game_over_text = self.game_font_game_over.render(" Game over press R to play again ! ",True,(50, 168, 82))
            self.window.blit(game_over_text,(150,200))
        if self.win:
            pygame.draw.rect(self.window, (20, 20, 40), (150, 180, 360, 80))
            game_over_text = self.game_font_game_over.render(" GOOD JOB ! R to play again ! ",True,(50, 168, 82))
            self.window.blit(game_over_text,(150,200))
        pygame.display.flip()
        self.clock.tick(60)

        
    def main_loop(self):
        while True:
            self.check_events()
            self.update()
            self.draw_window()

ProjectGame()