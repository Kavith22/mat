import pygame
import sys
pygame.init()

screen=pygame.display.set_mode(size=(1700,1000))
pygame.display.set_caption('match')
font=pygame.font.SysFont('Comic sans',50)
ludo=pygame.image.load('PyGame/Match Game/Images/ludo.png')
ludoh=pygame.Rect(100,200,100,100)
candy=pygame.image.load('PyGame/Match Game/Images/candy.jpg')
candyh=pygame.Rect(100,100,100,100)
subsurf=pygame.image.load('PyGame/Match Game/Images/subsurf.png')
subh=pygame.Rect(100,300,100,100)
tr=pygame.image.load('PyGame/Match Game/Images/tr.png')
trh=pygame.Rect(100,400,100,100)
ludor=font.render('LUDO',True,'white')
ludorh=pygame.Rect(300,100,100,100)
candyr=font.render('CANDY',True,'white')
candyrh=pygame.Rect(300,300,100,100)
subsurfr=font.render('SUBWAY SURFER',True,'white')
subrh=pygame.Rect(300,200,100,100)
trr=font.render('TEMPLE RUN',True,'white')
trrh=pygame.Rect(300,400,100,100)
images={'ludo':{'name':ludoh,'click': False},'candy':{'name':candyh,'click': False},'subsurf':{'name':subh,'click': False},'tr':{'name':trh,'click': False}}
text={'ludo':{'name':ludorh,'click': False},'candy':{'name':candyrh,'click': False},'subsurf':{'name':subrh,'click': False},'tr':{'name':trrh,'click': False}}

def draw():
    screen.blit(candy,(100,100))
    screen.blit(ludo,(100,200))
    screen.blit(subsurf,(100,300))
    screen.blit(tr,(100,400))
    screen.blit(ludor,(300,100))
    screen.blit(candyr,(300,300))
    screen.blit(subsurfr,(300,200))
    screen.blit(trr,(300,400))

clickimage=False

while True:
    draw()
    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.MOUSEBUTTONDOWN:
            if clickimage==False:
                for game in images:
                    if images[game]['name'].collidepoint(pygame.mouse.get_pos()):
                        print('YES')
                        s=pygame.mouse.get_pos()
                        pygame.draw.circle(screen, 'white', s, 10)
                        print(game)
                        clickimage=game
            else:
                for name in text:
                    if text[name]['name'].collidepoint(pygame.mouse.get_pos()):
                        d=pygame.mouse.get_pos()
                        pygame.draw.circle(screen, 'white', d, 10)
                        pygame.draw.line(screen, 'white',s,d,10 )
                        print(name)
                        clickimage=False
                    
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()