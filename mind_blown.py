# Welcome. You're about to make your computer draw infinity.
#
# Below is the Mandelbrot set: one of the most famous shapes in math.
# It is INFINITELY detailed — you can zoom in forever and keep finding
# new patterns. And the rule that creates it? One line of arithmetic:
#
#     take a point, square it, add the original, repeat.
#
# That's it. No artist drew this. The picture is hidden inside numbers,
# and ~20 lines of code is enough to reveal it.
#
# Run it:    python3 mind_blown.py


WIDTH, HEIGHT = 80, 30          # size of the picture (in characters)
MAX_ITER = 50                   # how hard we look before giving up
CHARS = " .:-=+*#%@"            # darker chars = point "escapes" faster

for y in range(HEIGHT):
    row = ""
    for x in range(WIDTH):
        # Turn this pixel into a point on the complex plane.
        cx = (x / WIDTH) * 3.5 - 2.5
        cy = (y / HEIGHT) * 2.0 - 1.0

        # Start at zero, then repeatedly do:  z = z*z + c
        zx, zy = 0.0, 0.0
        i = 0
        while zx * zx + zy * zy < 4 and i < MAX_ITER:
            zx, zy = zx * zx - zy * zy + cx, 2 * zx * zy + cy
            i += 1

        # Pick a character based on how long the point survived.
        row += CHARS[i * (len(CHARS) - 1) // MAX_ITER]
    print(row)


# ---- now play ----
# 1. Change WIDTH / HEIGHT to make it bigger.
# 2. Zoom in: replace the cx/cy lines with these to dive into a swirl:
#       cx = (x / WIDTH)  * 0.05 - 0.75
#       cy = (y / HEIGHT) * 0.05 - 0.10
# 3. Try MAX_ITER = 200. The edges sharpen. There is no "edge" really —
#    it's detail all the way down.
