# importing lib
import tkinter as tk
from PIL import Image,ImageTk
import random

# creating window
window = tk.Tk()
window.configure(bg="black")
window.geometry("1366x720")
window.title("Rolling the dice game")

dice = ["dice-one.png","dice-two.png","dice-three.png","dice-four.png","dice-five.png","dice-six.png"]

image1 = ImageTk.PhotoImage(Image.open(random.choice(dice)))
image2 = ImageTk.PhotoImage(Image.open(random.choice(dice)))

label1 = tk.Label(window,image=image1)
label2 = tk.Label(window,image=image2)

label1.image = image1
label2.image = image2

label1.place(x = 40 , y =100)
label2.place(x = 800 ,y =100)

def dice_roll():
    # die=Image.open(dice)
    # die=die.resize((80,80),Image.LANCZOS)
    image1=ImageTk.PhotoImage(Image.open(random.choice(dice)))
    label1.configure(image = image1)
    label1.image = image1

    image2=ImageTk.PhotoImage(Image.open(random.choice(dice)))
    label2.configure(image = image2)
    label2.image = image2

button =tk.Button(window,text="ROLL",bg="white",font= "Times 15 bold",command=dice_roll)
button.place(x=640,y=10)

window.resizable(0,0)
window.mainloop()

