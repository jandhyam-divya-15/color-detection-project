import cv2
import pandas as pd

# Reading image
img = cv2.imread("sample.jpg")

# Variables
clicked = False
r = g = b = xpos = ypos = 0

# Read csv file
index = ["color", "color_name", "hex", "R", "G", "B"]
csv = pd.read_csv("colors.csv", names=index, header=None)

# Function to get color name
def getColorName(R, G, B):
    minimum = 10000

    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + \
            abs(G - int(csv.loc[i, "G"])) + \
            abs(B - int(csv.loc[i, "B"]))

        if d <= minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]

    return cname

# Mouse click event
def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked

    if event == cv2.EVENT_LBUTTONDBLCLK:
        clicked = True
        xpos = x
        ypos = y

        b, g, r = img[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

# Create window
cv2.namedWindow('Color Detection')
cv2.setMouseCallback('Color Detection', draw_function)

while True:

    cv2.imshow("Color Detection", img)

    if clicked:

        # Rectangle
        cv2.rectangle(img, (20, 20), (750, 60), (b, g, r), -1)

        # Text
        text = getColorName(r, g, b) + ' R=' + str(r) + ' G=' + str(g) + ' B=' + str(b)

        cv2.putText(img, text, (50, 50), 2, 0.8,
                    (255, 255, 255), 2, cv2.LINE_AA)

        clicked = False

    # Exit on ESC key
    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()