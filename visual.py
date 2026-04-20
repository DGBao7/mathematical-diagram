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

        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self , points):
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
            
        def drawDiagram(points):
            pygame.draw.lines(self.screen , data.black , False , points , 1)
            
        self.screen.fill(data.white)
        coordinateAxes()
        drawDiagram(points)

    def run(self , points):
        while self.running:
            self.handle_events()
            self.draw(points)
            pygame.display.flip()

            self.clock.tick(self.fps)

        pygame.quit()
        sys.exit()
        
App = app()