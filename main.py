#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat - generates a funny caption-free image"""

import sys
import os
import math
from PIL import Image, ImageDraw, ImageFont

# Create 1024x1024 canvas with off-white background
img = Image.new('RGB', (1024, 1024), (255, 250, 220))
draw = ImageDraw.Draw(img)

# Sleepy orange cat (simplified - orange color)
# Cat head area
cat_center = (700, 400)
cat_head_color = (255, 218, 185)  # Light orange/peach

# Draw cat head ellipse
draw.ellipse([cat_center[0]-150, cat_center[1]-180, cat_center[0]+150, cat_center[1]+180], fill=cat_head_color)

# Cat ears
ear_color = (255, 218, 185)
# Left ear - top-left
draw.ellipse([cat_center[0]-230, cat_center[1]-180, cat_center[0]-180, cat_center[1]-100], fill=ear_color)
# Right ear - top-right (y coordinates corrected: y0 < y1)
draw.ellipse([cat_center[0]+180, cat_center[1]-180, cat_center[0]+230, cat_center[1]-100], fill=ear_color)

# Closed eyes
eye_color = (0, 0, 0)
# Left eye
draw.ellipse([cat_center[0]-70, cat_center[1]-20, cat_center[0]-50, cat_center[1]+20], fill=eye_color)
# Right eye
draw.ellipse([cat_center[0]+50, cat_center[1]-20, cat_center[0]+70, cat_center[1]+20], fill=eye_color)

# Alarm clock on the left
clock_color = (47, 79, 79)  # Dark slate gray
draw.rectangle([100, 300, 300, 600], fill=clock_color)

# Clock face
draw.rectangle([180, 450, 220, 550], fill=(255, 255, 255))  # White face area

# Clock numbers (simple)
for i in range(1, 13):
    angle = (i - 3) * (math.pi / 6)  # 12 o'clock at top
    x = 200 + 50 * math.cos(angle)
    y = 500 - 50 * math.sin(angle)
    draw.text([x-8, y-12], str(i), fill=(0, 0, 0))

# Clock hands trying to wake the cat
# Hour hand (thicker, pointing toward cat)
draw.line([200, 550, 200 + 40 * math.sin(1.2), 550 - 40 * math.cos(1.2)],
          fill=(255, 99, 71), width=8)  # Tomato red

# Minute hand (thinner)
draw.line([200, 550, 200 + 60 * math.sin(2.8), 550 - 60 * math.cos(2.8)],
          fill=(255, 215, 0), width=5)  # Gold

# Cat's body
draw.ellipse([cat_center[0]-150, cat_center[1]+200, cat_center[0]+150, cat_center[1]+350], fill=cat_head_color)

# Cat paws
draw.ellipse([cat_center[0]-180, cat_center[1]+350, cat_center[0]-140, cat_center[1]+390], fill=cat_head_color)
draw.ellipse([cat_center[0]+140, cat_center[1]+350, cat_center[0]+180, cat_center[1]+390], fill=cat_head_color)

# "RING RING!" text
text_color = (255, 99, 71)  # Tomato red
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 50)
except:
    font = ImageFont.load_default()
draw.text([512, 80], "RING RING!", fill=text_color, font=font, anchor="mm")

# Cat's expressive face details
# Rosy cheeks
cheek_color = (255, 180, 180)
draw.ellipse([cat_center[0]-130, cat_center[1]-30, cat_center[0]-110, cat_center[1]-10], fill=cheek_color)
draw.ellipse([cat_center[0]+110, cat_center[1]-30, cat_center[0]+130, cat_center[1]-10], fill=cheek_color)

# Sleepy eyebrows - curved lines indicating sleep
eyebrow_color = (0, 0, 0)
# Left eyebrow (as two points for a curved line)
draw.line([cat_center[0]-100, cat_center[1]-80, cat_center[0]-60, cat_center[1]-40], 
          fill=eyebrow_color, width=4)
# Right eyebrow
draw.line([cat_center[0]+60, cat_center[1]-80, cat_center[0]+100, cat_center[1]-40], 
          fill=eyebrow_color, width=4)

# Save the image
output_path = '/output/entry.png'
try:
    img.save(output_path, 'PNG')
    print(f"Image saved to {output_path}", file=sys.stderr)
except Exception as e:
    print(f"Error saving image: {e}", file=sys.stderr)
    sys.exit(1)