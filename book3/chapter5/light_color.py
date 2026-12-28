import cv2
import numpy as np

def by_position(light):
    """The brightest third wins: top, middle, or bottom."""
    gray = cv2.cvtColor(light, cv2.COLOR_BGR2GRAY)
    third = len(gray) // 3
    glow = [gray[:third].mean(), gray[third:2 * third].mean(),
            gray[2 * third:].mean()]
    return ["red", "yellow", "green"][np.argmax(glow)]

def by_color(light):
    """Find the pixels that glow. What color are most of them?"""
    hsv = cv2.cvtColor(light, cv2.COLOR_BGR2HSV).astype(float)
    hue, strong, bright = hsv.reshape(-1, 3).T
    red = (hue < 10) | (hue > 165)
    yellow = (hue >= 10) & (hue < 35)
    green = (hue > 60) & (hue < 98)       # skip sky blue
    glow = strong * bright * (red | yellow | green)
    best = glow.argsort()[-max(5, len(glow) // 50):]
    votes = [red[best].sum(), yellow[best].sum(),
             green[best].sum()]
    return ["red", "yellow", "green"][np.argmax(votes)]
