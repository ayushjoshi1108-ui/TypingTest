from tkinter import *
from tkinter import messagebox
import random

count = 60
timer_started = False
result_shown = False

def update_timer():
    global count
    if count > 0:
        count -= 1
        app.after(1000, update_timer)
        update_timer_label.config(text=f"Timer\n00:{count:02d}")
    else:
        update_timer_label.config(text="Time's Up!")
        if not result_shown:
            show_result()

def show_result():
    global result_shown
    result_shown = True
    typed = textbox.get("1.0", "end-1c")
    
    if len(typed) == 0:
        messagebox.showinfo("Result", "Kuch type nahi kiya!")
        return
    
    correct_chars = sum(1 for i, c in enumerate(typed) if i < len(line) and c == line[i])
    timetaken_min = (60 - count) / 60
    words = correct_chars / 5
    accuracy = int((correct_chars / len(typed)) * 100)
    wpm = int(words / timetaken_min) if timetaken_min > 0 else 0
    
    messagebox.showinfo("WELL DONE 🎉", f"🚀 WPM: {wpm}\n\n✅ Accuracy: {accuracy}%")

def key_pressed(event):
    global timer_started
    if not timer_started:
        timer_started = True
        update_timer()
    app.after(10, check_text)

def check_text():
    global result_shown
    typed = textbox.get("1.0", "end-1c")

    textbox.tag_remove("correct", "1.0", "end")
    textbox.tag_remove("wrong", "1.0", "end")

    correct = 0
    for i, char in enumerate(typed):
        if i < len(line):
            if char == line[i]:
                correct += 1
                textbox.tag_add("correct", f"1.{i}", f"1.{i+1}")
            else:
                textbox.tag_add("wrong", f"1.{i}", f"1.{i+1}")

    textbox.tag_config("correct", foreground="green")
    textbox.tag_config("wrong", foreground="red")

    if len(typed) >= len(line) and not result_shown:
        show_result()
        reset()  

def reset():
    global count, timer_started, result_shown, line
    
    count = 60
    timer_started = False
    result_shown = False
    
    textbox.delete("1.0", "end")
    update_timer_label.config(text="Timer\n00:60")
    
    
    with open("python/typingspeed/typing_test.txt", "r") as f:
        line = random.choice(f.readlines()).strip()
    towrite.config(text=line)

app = Tk()
app.title("Typing Speed Test🎹")
app.state("zoomed")
app.configure(bg="lightblue")

with open("python/typingspeed/typing_test.txt", "r") as f:
    line = random.choice(f.readlines()).strip()

label = Label(app, text="SPEED TEST", font=("Arial", 40, "bold"), bg="lightblue", fg="white")
label.place(x=768, y=100, anchor="center")

update_timer_label = Label(app, text="Timer\n00:60", font=("Arial", 20, "bold"), bg="lightblue", fg="darkgrey")
update_timer_label.place(x=10, y=0)

towrite = Label(app, text=line, bg="lightblue", fg="grey", font=("Arial", 20, "bold"), wraplength=1400)
towrite.place(x=768, y=200, anchor="center")

textbox = Text(app, width=70, height=5, font=("Arial", 20), fg="black")
textbox.place(x=768, y=340, anchor="center")

textbox.bind("<Key>", key_pressed)
app.mainloop()