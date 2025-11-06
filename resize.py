from tkinter import *
from PIL import Image, ImageTk

root = Tk()

def display_resized_image(image_path, new_width, new_height):
    resized_img = resized_image("dice-one.png", 200, 200)
    photo_image = ImageTk.PhotoImage(resized_img)

    # Create a label widget to display the image
    image_label = Label(root, image=photo_image)
    image_label.pack()

# Example usage:
display_resized_image("path/to/your/image.png", 250, 250)

root.mainloop()
