from PIL import Image, ImageDraw

# Create a blue icon
img = Image.new("RGBA", (256, 256), "#2563EB")
draw = ImageDraw.Draw(img)

# Draw a white book
draw.rectangle((55, 45, 125, 205), fill="white")
draw.rectangle((131, 45, 201, 205), fill="#E5E7EB")

# Draw book lines
draw.line((70, 80, 110, 80), fill="#2563EB", width=5)
draw.line((70, 100, 110, 100), fill="#2563EB", width=5)
draw.line((146, 80, 186, 80), fill="#2563EB", width=5)
draw.line((146, 100, 186, 100), fill="#2563EB", width=5)

# Save as ICO with multiple sizes
img.save(
    "library.ico",
    format="ICO",
    sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
)
img.save("library.png")
print("New library icon created!")
