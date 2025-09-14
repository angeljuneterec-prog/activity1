from PIL import Image, ImageDraw, ImageFont


canva = Image.new("RGBA", (500,700), "white")
draw = ImageDraw.Draw(canva)

font = ImageFont.truetype("Poppins/Poppins-Bold.ttf", 22)

img1 = Image.open("intrams.jpg").resize((500, 250))
img2 = Image.open("sleep.jpg").resize((500, 303))

canva.paste(img1, (0, 77))
canva.paste(img2, (0, 397))

draw.text((21, 23), "Sila sa intrams", fill="black", font=font)
draw.text((11, 342), "Ako na nagpa attendance ra", fill="black", font=font)

canva.show()

canva.save("CSELEC3_CS3A_TerecAngelJune_Activity1.png")
