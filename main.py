import mathematic
import visual

def main():
    expr = "2x"
    result = mathematic.Engine.calculate(expr)
    
    var = mathematic.Engine.getVars(expr)
    points = mathematic.Engine.getPoints(expr , var)
    
    visual.App.run(points)   

main()