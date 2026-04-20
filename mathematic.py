import math
import data
import sys

class engine:
    def __init__(self):
        self.functions = {
            "sin": (self.sin , 1),
            "cos": (self.cos , 1)
        }

        # Mức độ ưu tiên
        self.operators = {
            "+": (1 , lambda a , b: a + b),
            "-": (1 , lambda a , b: a - b),
            "*": (2 , lambda a , b: a * b),
            "/": (2 , lambda a , b: a / b),
            "^": (3 , lambda a , b: a ** b)
        }

    def sin(self , x):
        return math.sin(x * math.pi / 180)

    def cos(self , x):
        return math.cos(x * math.pi / 180)

    def tokenize(self , s):
        tokens = []
        i = 0

        while i < len(s):
            c = s[i]

            if c == " ":
                i += 1
                continue

            if c.isdigit() or c == ".":
                num = c
                i += 1
                dot = 0

                while i < len(s) and (s[i].isdigit() or s[i] == "."):
                    if s[i].isdigit():
                        num += s[i]
                        i += 1
                        continue
                    
                    if s[i] == "." and dot == 0:
                        num += s[i]
                        i += 1
                        dot += 1
                        continue
                    else:
                        return "ERROR"

                tokens.append(("NUMBER" , float(num)))
                continue

            if c.isalpha():
                name = c
                i += 1

                while i < len(s) and s[i].isalpha():
                    name += s[i]
                    i += 1

                tokens.append(("IDENT" , name))
                continue

            if c in "+-*/^":
                tokens.append(("OP" , c))
                i += 1
                continue

            if c == "(":
                tokens.append(("LPAREN" , c))
                i += 1
                continue

            if c == ")":
                tokens.append(("RPAREN" , c))
                i += 1
                continue

            if c == ",":
                tokens.append(("COMMA" , c))
                i += 1
                continue
            
        return tokens

    def shuntingYard(self , tokens):
        if tokens == "ERROR":
            return tokens
        
        output = []
        stack = []

        prev = None

        for t , v in tokens:
            if t == "NUMBER":
                output.append((t , v))
            elif t == "IDENT":
                if v in self.functions:
                    stack.append(("FUNC" , v))
                else:
                    output.append(("VAR" , v))
            elif t == "OP":
                if v == "-" and (prev is None or prev[0] in ["OP" , "LPAREN" , "COMMA"]):
                    output.append(("NUMBER" , 0))
                    
                while stack:
                    top_t , top_v = stack[-1]

                    if top_t == "OP":
                        if self.operators[top_v][0] >= self.operators[v][0]:
                            output.append(stack.pop())
                        else:
                            break
                    else:
                        break

                stack.append(("OP" , v))
            elif t == "LPAREN":
                stack.append((t , v))
            elif t == "RPAREN":
                while stack and stack[-1][0] != "LPAREN":
                    output.append(stack.pop())

                if stack:
                    stack.pop()

                if stack and stack[-1][0] == "FUNC":
                    output.append(stack.pop())
                    
            elif t == "COMMA":
                while stack and stack[-1][0] != "LPAREN":
                    output.append(stack.pop())

            prev = (t , v)

        while stack:
            output.append(stack.pop())

        return output

    def evaluate(self , postfix):
        if postfix == "ERROR":
            return postfix

        stack = []
        variables = {}

        for t , v in postfix:
            if t == "NUMBER":
                stack.append(v)
            elif t == "VAR":
                stack.append(variables.get(v , 0))
            elif t == "OP":
                b = stack.pop()
                a = stack.pop()
                stack.append(self.operators[v][1](a , b))
            elif t == "FUNC":
                func , argc = self.functions[v]
                args = []

                for _ in range(argc):
                    args.append(stack.pop())

                args.reverse()
                stack.append(func(*args))

        return stack[0]
    
    def getVars(self , expr):
        for i in range(len(expr)):
            if expr[i] == "x":
                return "x"
            
        return ""
    
    def replaceVars(self , expr , input):
        expr = expr.split("x")
        output = ""
        
        for i in range(len(expr) - 1):
            output += f"{expr[i]} * {input} "
        
        return output

    def calculate(self , expr):
        tokens = self.tokenize(expr)
        postfix = self.shuntingYard(tokens)
        return self.evaluate(postfix)
    
    def getPoints(self , expr , var):
        points = []
        
        if var == "":
            for px in range(data.number):
                x = px / 100 - 5
                y = self.calculate(expr)
                
                sx = px
                sy = (data.height / 2 - y * data.pixel)
                
                print(x , y)
                
                points.append((sx , sy))
        else:
            for px in range(data.number):
                x = px / 100 - 5
                
                if x < data.width / 2:
                    operation = self.replaceVars(expr , -x)
                    y = self.calculate(operation)
                else:
                    operation = self.replaceVars(expr , x)
                    y = self.calculate(operation)
                    
                
                sx = px
                sy = (data.height / 2 - y * data.pixel)
                
                print(x , y)
                
                points.append((sx , sy))
        
        return points
    
Engine = engine()