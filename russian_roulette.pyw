import tkinter as tk
import random
import time
import math

bullets=[0,0,0,0,0,1]
drum_currenti=0
alive=True
isFiring=False
isRolling=False

intensity=1
time_spent=0

random.shuffle(bullets)

def lerp(a,b,t):
    return a+(b-a)*t

def sine(text):
    global isFiring
    global isRolling
    global time_spent
    global intensity
    global alive
    global drum_currenti
    if isFiring:
        intensity+=0.05
    else:
        if alive:
            if not isRolling:
                intensity=lerp(intensity,1,0.03*time.process_time())
            else:
                intensity = lerp(intensity, 1, 0.01 * time.process_time())
        else:
            intensity = lerp(intensity, 0, 0.015 * time.process_time())
    time_spent+=0.05*intensity
    sinewave=((math.sin(time_spent)+1)*(2+.5*intensity))+13
    text.pack_configure(pady=sinewave)
    root.after(15,sine,text)

def checkchances(items,root,text):
    global isFiring
    global alive
    global drum_currenti
    if bullets[drum_currenti]!=1:
        text.config(text="..and nothing happens")
        isFiring=False
        drum_currenti+=1
    else:
        alive=False
        text.config(text="BOOM",bg="#4b1d1d")
        root.config(bg="#4b1d1d")
        for i in items:
            i.pack_forget()
        isFiring=False
def resetchances(text):
    global isFiring
    global isRolling
    global alive
    global drum_currenti
    random.shuffle(bullets)
    drum_currenti=0
    text.config(text="Choose your next action wisely.")
    isRolling = False

def fire(text):
    global isFiring
    global isRolling
    global alive
    if alive and not isFiring and not isRolling:
        text.config(text="You squeeze the trigger...")
        isFiring=True
        root.after(random.randint(30,60)*100,checkchances,{btn_fire,btn_roll},root,text)

def roll(text):
    global isFiring
    global isRolling
    global intensity
    global alive
    if alive and not isFiring and not isRolling:
        isRolling=True
        intensity=15
        text.config(text="You roll the drum..")
        root.after(random.randint(60,80)*100,resetchances,text)


root = tk.Tk()
root.geometry('550x300')
root.config(bg="#2e3745")

fatetxt = tk.Label(
    root,
    bg="#2e3745",
    fg="#e7e8ea",
    text="Choose your next action wisely.",
    font=("Bahnschrift",28)
)
fatetxt.pack()

btn_fire = tk.Button(
    root,
    bg="#363f4e",
    fg="#e7e8ea",
    activeforeground="#e7e8ea",
    activebackground="#172131",
    text="fire",
    width=10,
    height=2,
    relief=tk.FLAT,
    font=("Bahnschrift",20)
)
btn_fire.config(command=lambda: fire(fatetxt))
btn_fire.pack(
    padx=50,
    pady=30,
    side=tk.LEFT
)

btn_roll = tk.Button(
    root,
    bg="#363f4e",
    fg="#e7e8ea",
    activeforeground="#e7e8ea",
    activebackground="#172131",
    text="roll",
    width=10,
    height=2,
    relief=tk.FLAT,
font=("Bahnschrift",20)
)
btn_roll.config(command=lambda: roll(fatetxt))
btn_roll.pack(
    padx=40,
    pady=30,
    side=tk.RIGHT
)

sine(fatetxt)

root.title("russian roulette")
root.mainloop()