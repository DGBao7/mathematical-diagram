import data
import pygame
import sys
import mathematic

class app:
    def __init__(self):
        pygame.init()

        self.width = data.width
        self.height = data.height

        self.screen = pygame.display.set_mode((self.width , self.height))
        pygame.display.set_caption("Mathematical diagram")

        self.clock = pygame.time.Clock()
        self.fps = 120

        self.font = pygame.font.SysFont(None , 36)

    def handle_events(self , State):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                State.running = False
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    State.text = State.text[: -1]
                else:
                    State.text += event.unicode
    
    def draw(self , State):
        def coordinateAxes():
            center = (data.width / 2 , data.height / 2)
            
            x_start = (0 , data.height / 2)
            x_end = (data.width , data.height / 2)
            
            y_start = (data.width / 2 , 0)
            y_end = (data.width / 2 , data.height)
                
            x = data.width / 2
            while x >= 0:
                x -= data.pixel
                pygame.draw.circle(self.screen , data.black ,
                                   (x , data.height / 2) , 3)
                pygame.draw.circle(self.screen , data.black ,
                                   (data.width - x , data.height / 2) , 3)
                
            y = data.height / 2
            while y >= 0:
                y -= data.pixel
                pygame.draw.circle(self.screen , data.black ,
                                   (data.width / 2 , y) , 3)
                pygame.draw.circle(self.screen , data.black ,
                                   (data.width / 2 , data.height - y) , 3)
            
            pygame.draw.circle(self.screen , data.black ,
                               center , 3)
            pygame.draw.line(self.screen , data.black , 
                             x_start , x_end , 1)
            pygame.draw.line(self.screen , data.black , 
                             y_start , y_end , 1)
            
        def drawDiagram(State):
            if State.points == []:
                pass
            else:
                for i in range(len(State.points) - 1):

                    x1 , y1 = State.points[i]
                    x2 , y2 = State.points[i + 1]

                    if abs(y1 - y2) < 50:   # tránh nối khi nhảy mạnh
                        pygame.draw.line(self.screen , data.black , 
                                         (x1 , y1) , (x2 , y2) , 1)
            
        def drawText(State):
            text_render = self.font.render(f"{State.text}" , True , data.black)
            rect = pygame.Rect(
                10 ,
                data.height - 150 ,
                400 , 
                50
            )
            text_rect = text_render.get_rect(center = rect.center)
            
            self.screen.blit(text_render , text_rect)
            pygame.draw.rect(self.screen , data.black , rect , 3)
            
        self.screen.fill(data.white)
        coordinateAxes()
        drawDiagram(State)
        drawText(State)
        
        pygame.display.flip()
        self.clock.tick(self.fps)
        
App = app()