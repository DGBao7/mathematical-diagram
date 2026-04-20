sx = px
            operation = self.replaceVars(expr , sx - data.width / 2)
            sy = data.height / 2 - self.calculate(operation)