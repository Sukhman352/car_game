import pygame
import pygame.freetype
import time
import random
import sys


pygame.init()

gray = (94, 94, 94)
dark_gray=(75, 75, 75)
black = (0, 0, 0)
Yellow = (255, 255, 0)
Cyan = (0, 255, 255)
Red = (255, 70, 0)
Bright_Yellow = (255, 215, 0)
Bright_Cyan = (0, 255, 255)
Bright_Red = (255, 69, 0)
WHITE = (255, 255, 255)


display_width = 800
display_height = 600

pause = False
high_score = 0


gamedisplays = pygame.display.set_mode((display_width, display_height))
pygame.display.set_caption("Car Game")
clock = pygame.time.Clock()


try:
    carimg = pygame.image.load("black_car.png")
    backgroundpic = pygame.image.load("grass2.jpg")
    yellow = pygame.image.load("yellow strip.png")
    strip = pygame.image.load("white strip.png")
    intro_background = pygame.image.load("main pic.jpg")
    instruction_background = pygame.image.load("ai intro pic.jpg")
except pygame.error as e:
    print(f"Error loading images: {e}")
    sys.exit()

car_width = 100

def load_high_score():
    global high_score
    try:
        with open("high_score.txt", "r") as file:
            high_score = int(file.read())
    except (FileNotFoundError, ValueError):
        high_score = 0

def save_high_score(new_high_score):
    with open("high_score.txt", "w") as file:
        file.write(str(new_high_score))




def intro_loop():
    intro = True
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        gamedisplays.blit(intro_background, (0, 0))
        button("START", 150, 520, 100, 50, Yellow, Bright_Yellow, "play")
        button("QUIT", 550, 520, 100, 50, Cyan, Bright_Cyan, "quit")
        button("INSTRUCTION", 300, 520, 200, 50, Red, Bright_Red, "intro")
        pygame.display.update()
        clock.tick(50)

def button(msg, x, y, w, h, ic, ac, action=None):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if x + w > mouse[0] > x and y + h > mouse[1] > y:
        pygame.draw.rect(gamedisplays, ac, (x, y, w, h))
        if click[0] == 1 and action is not None:
            pygame.time.delay(200)  
            if action == "play":
               countdown()
            elif action == "quit":
                pygame.quit()
                quit()
            elif action == "intro":
                introduction()
            elif action == "menu":
                intro_loop()
            elif action == "pause":
                global pause
                pause = True
                paused()
            elif action == "unpause":
                unpaused()

    else:
        pygame.draw.rect(gamedisplays, ic, (x, y, w, h))
    smalltext = pygame.font.Font("freesansbold.ttf", 20)
    textsurf, textrect = text_object(msg, smalltext)
    textrect.center = ((x + (w / 2)), (y + (h / 2)))
    gamedisplays.blit(textsurf, textrect)

def introduction():
    intro = True
    while intro:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        gamedisplays.blit(instruction_background, (0, 0))
        font = pygame.freetype.SysFont('Arial', 24)
        
        def draw_text(text, pos, font, color=black, shadow=True, shadow_color=WHITE):
            if shadow:
                font.render_to(gamedisplays, (pos[0] + 2, pos[1] + 2), text, shadow_color)
            font.render_to(gamedisplays, pos, text, color)

        draw_text("INSTRUCTION", (300, 100), font, Red, True, WHITE)
        draw_text("This is a car game in which you need to dodge the coming cars", (100, 150), font, black, True, WHITE)
        draw_text("CONTROLS", (300, 200), font, black, True, WHITE)
        draw_text("P: PAUSE", (100, 250), font, black, True, WHITE)
        draw_text("ARROW LEFT: LEFT TURN", (100, 300), font, black, True, WHITE)
        draw_text("ARROW RIGHT: RIGHT TURN", (100, 350), font, black, True, WHITE)
        draw_text("A: ACCELERATOR", (100, 400), font, black, True, WHITE)
        draw_text("B: BRAKE", (100, 450), font, black, True, WHITE)

        button("BACK", 600, 450, 100, 50, Red, Bright_Red, "menu")
        pygame.display.update()
        clock.tick(30)

def paused():
    global pause
    largetext = pygame.font.Font("freesansbold.ttf", 80)
    while pause:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
           
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    unpaused()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    quit()
                elif event.key == pygame.K_r:
                    gameloop()
                elif event.key == pygame.K_m:
                    intro_loop()
        gamedisplays.blit(instruction_background, (0, 0))
        TextSurf, TextRect = text_object("PAUSED", largetext)
        TextRect.center = ((display_width / 2), (display_height / 2) - 100)
        gamedisplays.blit(TextSurf, TextRect)
        button("CONTINUE", 150, 450, 150, 50, Yellow, Bright_Yellow, "unpause")
        button("RESTART", 350, 450, 150, 50, Cyan, Bright_Cyan, "play")
        button("MAIN MENU", 550, 450, 200, 50, Red, Bright_Red, "menu")
        
        smallfont = pygame.font.Font("freesansbold.ttf", 20)
        controls_text = [
            "Press C to Continue",
            "Press R to Restart",
            "Press M for Main Menu",
            "Press Q to Quit"
        ]
        for idx, line in enumerate(controls_text):
            TextSurf, TextRect = text_object(line, smallfont)
            TextRect.center = ((display_width / 2), (display_height / 2) + idx * 25)
            gamedisplays.blit(TextSurf, TextRect)
        pygame.display.update()
        clock.tick(30)

def unpaused():
    global pause
    pause = False

def countdowm_background():
    font=pygame.font.SysFont(None,25)
    x = (display_width * 0.45)
    y = (display_height * 0.8)
    gamedisplays.blit(backgroundpic, (0, 0))
    gamedisplays.blit(backgroundpic, (0, 200))
    gamedisplays.blit(backgroundpic, (0, 400))
    gamedisplays.blit(backgroundpic, (725, 0))
    gamedisplays.blit(backgroundpic, (725, 200))
    gamedisplays.blit(backgroundpic, (725, 400))
    gamedisplays.blit(yellow, (350, 0))
    gamedisplays.blit(yellow, (350, 100))
    gamedisplays.blit(yellow, (350, 200))
    gamedisplays.blit(yellow, (350, 300))
    gamedisplays.blit(yellow, (350, 400))
    gamedisplays.blit(yellow, (350, 500))
    gamedisplays.blit(strip, (120, 0))
    gamedisplays.blit(strip, (120, 100))
    gamedisplays.blit(strip, (120, 200))
    gamedisplays.blit(strip, (650, 0))
    gamedisplays.blit(strip, (650, 100))
    gamedisplays.blit(strip, (650, 200))
    gamedisplays.blit(carimg,(x,y))
    text=font.render("DODGED: 0",True,black)
    score=font.render("SCORE: 0",True,black)
    gamedisplays.blit(text,(0,50))
    gamedisplays.blit(score,(0,30))
    button("Pause", 650, 0, 150, 50, Yellow, Bright_Yellow, "pause")

def countdown():
    countdown=True

    while countdown:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
                sys.exit()
        gamedisplays.fill(gray)
        countdowm_background()
        largetext = pygame.font.Font("freesansbold.ttf", 115)
        TextSurf, TextRect = text_object("3", largetext)
        TextRect.center = ((display_width / 2), (display_height / 2))
        gamedisplays.blit(TextSurf, TextRect)
        pygame.display.update()
        clock.tick(1)
        gamedisplays.fill(gray)
        countdowm_background()
        largetext = pygame.font.Font("freesansbold.ttf", 115)
        TextSurf, TextRect = text_object("2", largetext)
        TextRect.center = ((display_width / 2), (display_height / 2))
        gamedisplays.blit(TextSurf, TextRect)
        pygame.display.update()
        clock.tick(1)
        gamedisplays.fill(gray)
        countdowm_background()
        largetext = pygame.font.Font("freesansbold.ttf", 115)
        TextSurf, TextRect = text_object("1", largetext)
        TextRect.center = ((display_width / 2), (display_height / 2))
        gamedisplays.blit(TextSurf, TextRect)
        pygame.display.update()
        clock.tick(1)
        gamedisplays.fill(gray)
        countdowm_background()
        largetext = pygame.font.Font("freesansbold.ttf", 115)
        TextSurf, TextRect = text_object("GO!!!", largetext)
        TextRect.center = ((display_width / 2), (display_height / 2))
        gamedisplays.blit(TextSurf, TextRect)
        pygame.display.update()
        clock.tick(1)
        gameloop()

        




    


def obstacle(obs_startx, obs_starty, obs):
    try:
        obs_pic = pygame.image.load(f"car{obs + 1}.png")
    except pygame.error as e:
        print(f"Error loading obstacle image: {e}")
        sys.exit()
    gamedisplays.blit(obs_pic, (obs_startx, obs_starty))

def score_system(passed, score):
    font = pygame.font.SysFont(None, 25)
    text = font.render("Passed: " + str(passed), True, black)
    score_text = font.render("Score: " + str(score), True, Cyan)
    high_score_text = font.render("High Score: " + str(high_score), True, Cyan)
    gamedisplays.blit(text, (0, 50))
    gamedisplays.blit(score_text, (0, 30))
    gamedisplays.blit(high_score_text, (0, 70))

    
    

def text_object(text, font):
    textsurface = font.render(text, True, black)
    return textsurface, textsurface.get_rect()



def message_display(text):
    largetext = pygame.font.Font("freesansbold.ttf", 80)
    textsurf, textrect = text_object(text, largetext)
    textrect.center = ((display_width / 2), (display_height / 2))
    gamedisplays.blit(textsurf, textrect)
    pygame.display.update()
    time.sleep(2)

def crash():
    global score,high_score
    message_display("YOU CRASHED")
    time.sleep(1)
    if score > high_score:
        high_score = score
        save_high_score(high_score)  
    intro_loop()







def background():
    gamedisplays.blit(backgroundpic, (0, 0))
    gamedisplays.blit(backgroundpic, (0, 200))
    gamedisplays.blit(backgroundpic, (0, 400))
    gamedisplays.blit(backgroundpic, (725, 0))
    gamedisplays.blit(backgroundpic, (725, 200))
    gamedisplays.blit(backgroundpic, (725, 400))
    gamedisplays.blit(yellow, (350, 0))
    gamedisplays.blit(yellow, (350, 100))
    gamedisplays.blit(yellow, (350, 200))
    gamedisplays.blit(yellow, (350, 300))
    gamedisplays.blit(yellow, (350, 400))
    gamedisplays.blit(yellow, (350, 500))
    gamedisplays.blit(strip, (120, 0))
    gamedisplays.blit(strip, (120, 100))
    gamedisplays.blit(strip, (120, 200))
    gamedisplays.blit(strip, (650, 0))
    gamedisplays.blit(strip, (650, 100))
    gamedisplays.blit(strip, (650, 200))

def car(x, y):
    gamedisplays.blit(carimg, (x, y))

def gameloop():
    global pause
    x = (display_width * 0.45)
    y = (display_height * 0.8)
    x_change = 0
    obstacle_speed = 9
    obs = 0
    obs_startx = random.randrange(200, (display_width - 200))
    obs_starty = -750
    obs_width = 100
    obs_height = 100
    passed = 0
    level = 0
    score = 0
    y2=7
    fps=120
    bumped = False
    while not bumped:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -5
                if event.key == pygame.K_RIGHT:
                    x_change = 5
                if event.key == pygame.K_a:
                    obstacle_speed += 2
                if event.key == pygame.K_b:
                    obstacle_speed -= 2
                if event.key == pygame.K_p:
                    pause = True
                    paused()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    x_change = 0

        x += x_change
        gamedisplays.fill(gray)

        rel_y = y2 % backgroundpic.get_rect().width
        gamedisplays.blit(backgroundpic,(0,rel_y-backgroundpic.get_rect().width))
        gamedisplays.blit(backgroundpic,(700,rel_y-backgroundpic.get_rect().width))
        if rel_y<800:
            gamedisplays.blit(backgroundpic, (0, rel_y))
            gamedisplays.blit(backgroundpic, (725, rel_y))
            gamedisplays.blit(yellow, (350, rel_y))
            gamedisplays.blit(yellow, (350, rel_y+100))
            gamedisplays.blit(yellow, (350, rel_y+200))
            gamedisplays.blit(yellow, (350, rel_y+300))
            gamedisplays.blit(yellow, (350, rel_y+400))
            gamedisplays.blit(yellow, (350, rel_y+500))
            gamedisplays.blit(yellow, (350, rel_y-100))
            gamedisplays.blit(strip, (120,rel_y-200 ))
            gamedisplays.blit(strip, (120, rel_y+20))
            gamedisplays.blit(strip, (120, rel_y+30))
            gamedisplays.blit(strip, (630,rel_y-100))
            gamedisplays.blit(strip, (630, rel_y+20))
            gamedisplays.blit(strip, (630, rel_y+30))

        y2+=obstacle_speed

        
        
       
        obs_starty += obstacle_speed
        obstacle(obs_startx, obs_starty, obs)
        car(x, y)

        score_system(passed, score)

        if x > 650 - car_width or x < 110:
            crash()
        if obs_starty > display_height:
            obs_starty = 0 - obs_height
            obs_startx = random.randrange(170, (display_width - 170))
            obs = random.randrange(0, 7)
            passed += 1
            score = passed * 10
            if int(passed) % 10 == 0:
                level += 1
                obstacle_speed += 2
                largetext = pygame.font.Font("freesansbold.ttf", 80)
                textsurf, textrect = text_object("LEVEL " + str(level), largetext)
                textrect.center = ((display_width / 2), (display_height / 2))
                gamedisplays.blit(textsurf, textrect)
                pygame.display.update()
                time.sleep(3)

        if y < obs_starty + obs_height:
            if (x > obs_startx and x < obs_startx + obs_width) or \
               (x + car_width > obs_startx and x + car_width < obs_startx + obs_width):
                    crash()

        button("Pause", 650, 0, 150, 50, Yellow, Bright_Yellow, "pause")

        pygame.display.update()
        clock.tick(60)

load_high_score()
intro_loop()
gameloop()
pygame.quit()
quit()
