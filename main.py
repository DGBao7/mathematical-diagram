import mathematic
import visual
import pygame
import sys

class state:
    def __init__(self):
        self.text = "x"
        self.running = True
        self.points = None

def main():
    State = state()
    App = visual.App
    
    # expr = visual.App.text
    # points = mathematic.Engine.getPoints(expr)
    
    # visual.App.run(points)   
    
    while State.running:
        App.handle_events(State)
        expr = State.text
        print(expr)
        
        try:
            State.points = mathematic.Engine.getPoints(expr)
            print(State.points)
        except:
            State.points = []
        
        App.draw(State)
        
    pygame.quit()
    sys.exit()

main()