#display the picture if 0 display as space and 1 display an *

picture = [
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 1],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
]


for row in picture:
    for pixel in row:
        if not (pixel):  # pixel is a truthy value
            print(" ", end="")
        else:
            print("*", end="")
    print("")  # need a new line  after everyrow
