from tkinter import *
from PIL import Image, ImageTk

root = Tk()
root.geometry('500x400')
image_path = "dice-five.png"

img = Image.open(image_path)
resized_img = img.resize((125, 125),Image.LANCZOS)

# Convert to a Tkinter-compatible PhotoImage
photo_image = ImageTk.PhotoImage(resized_img)

# Create a label widget to display the image
image_label = Label(root, image=photo_image)
image_label.pack()

root.mainloop()
