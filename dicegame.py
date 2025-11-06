import tkinter as tk
from tkinter import Label
from tkinter import filedialog
from PIL import Image,ImageTk
import random

# creating window
window = tk.Tk()
window.configure(bg="black")
window.geometry("400x400")
window.title("Rolling the dice game")


def dice_roll():

    print("Rolling the dice...")
    dice_images = [
      "dice-one.png",
      "dice-two.png",
      "dice-three.png",
      "dice-four.png",
      "dice-five.png",
      "dice-six.png"
  ]
    # path = "Dice simulator/dice-five.png"
    dice_index = random.randint(0,5)
    dice_path = dice_images[dice_index]

     # Load the selected dice image
    img = Image.open(dice_path)
    img = img.resize((200,200))   #resize image
    imgtk = ImageTk.PhotoImage(img)     # Convert the image to a format compatible with Tkinter
    imgLabel = Label(window,image=imgtk)       # Create a label to display the dice image
    # Clear any existing image before displaying the new one
    imgLabel.image = imgtk      # This ensures proper garbage collection
    imgLabel.place(x=100,y=100)

button =tk.Button(window,text="ROLL",bg="white",font= "Times 15 bold",command=dice_roll)
button.place(x=170,y=10)

# window.resizable(0,0)
# Keep the window open and responsive
window.mainloop()