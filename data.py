import json

with open("data.json" , "r") as f:
    data = json.load(f)
    
window = data["window"]
width = window["width"]
height = window["height"]

colors = data["colors"]
white = colors["white"]
black = colors["black"]

render = data["render"]
pixel = render["pixel"]

meticulous = data["meticulous"]
number = meticulous["number"]
size = meticulous["size"]