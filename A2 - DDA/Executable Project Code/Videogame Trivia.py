from tkinter import *
import random
from PIL import Image, ImageTk  
import requests
import html
import pygame

root = Tk()
root.title("Game Trivia")
root.geometry("600x400")
root.config(bg='#234567')
root.resizable(0, 0)

#Music
pygame.mixer.init()
pygame.mixer.music.load("Executable Project Code\Audio\Dreamland lofi.mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1, 0.0)


score = 0

#Functions---------------------------------------------------------------------------------------------------------------

#Switches frame
def switch_frame(frame):
    frame.tkraise()

#Fetches the questions from the API
def fetch_questions(difficulty):
    url = f"https://opentdb.com/api.php?amount=10&category=15&difficulty={difficulty}&type=multiple"
    try:
        response = requests.get(url)
        response.raise_for_status()  
        data = response.json()
        return data['results']
    except requests.exceptions.RequestException as e:
        print(f"Error fetching questions: {e}")
        return []  

#Display question and options in the GUI
def display_question(frame, question_data):
    #Clear the frame while keeping the background label
    for widget in frame.winfo_children():
        if widget != bg_label_quest:  #Doesn't destroy the background image
            widget.destroy()

    global score_label
    score_label = Label(frame, text=f"Score: {score}", bg='#586ae6', fg='white')
    score_label.pack(anchor='ne', padx=25, pady=10)

    question_text = html.unescape(question_data['question'])
    options = [html.unescape(opt) for opt in question_data['incorrect_answers']]
    options.append(html.unescape(question_data['correct_answer']))
    random.shuffle(options)

    question_label = Label(frame, text=question_text, bg='#dfdaf8', fg='#2b2354', wraplength=315, font=("Arial", 15))
    question_label.place(anchor=CENTER, relx=0.5, rely=0.2)

    #Options
    for i, option in enumerate(options):
        option_button = Button(frame, text=option, command=lambda opt=option: check_answer(opt, question_data['correct_answer'], frame))
        option_button.place(anchor=CENTER, relx=0.5, rely=0.48 + i * 0.1)

#Starts the game
def start_game(difficulty):
    global questions, question_index, score
    questions = fetch_questions(difficulty)
    question_index = 0
    score = 0  #Resets the score at the start of the game
    if questions:
        display_question(question_frame, questions[question_index])
        switch_frame(question_frame)
    else:
        error_label = Label(question_frame, text="Failed to load questions. Please try again later.", bg='#234567', fg='white')
        error_label.pack(pady=20)

#Displays the next question
def next_question():
    global question_index
    question_index += 1
    if question_index < len(questions):
        display_question(question_frame, questions[question_index])
    else:
        display_end_screen()
        switch_frame(end_frame)

#Checks whether the answer is correct or not
def check_answer(selected, correct, frame):
    global score
    if selected == correct:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was: {correct}")
        correct_label = Label(frame, text=f"The correct answer was: {correct}", bg='#c651e6', fg='yellow')  # Shows correct answer if the answer is wrong
        correct_label.place(anchor=CENTER, relx=0.5, rely=0.9)

    score_label.config(text=f"Score: {score}")
    root.after(1500, next_question)  #Wait for 1.5 seconds before showing the next question

def display_end_screen():
    end_label = Label(end_frame, text=f"Game Over! Your final score is: {score}", bg='#586ae6', fg='white', font=("Arial", 15))
    end_label.place(relx=0.5, rely=0.5, anchor=CENTER)

def displayMenu():
    switch_frame(task_frame)

#Frames--------------------------------------------------------------------------------------------------------------
menu_frame = Frame(root, bg='#dfdaf8')
menu_frame.place(relwidth=1, relheight=1)
bg_image_menu = Image.open("Executable Project Code\Images\Welcome Page.png")  
bg_photo_menu = ImageTk.PhotoImage(bg_image_menu)
bg_label_menu = Label(menu_frame, image=bg_photo_menu)
bg_label_menu.place(relwidth=1, relheight=1)

task_frame = Frame(root, bg='#dfdaf8')
task_frame.place(relwidth=1, relheight=1)
bg_image_task = Image.open("Executable Project Code\Images\Difficulty.png")  
bg_photo_task = ImageTk.PhotoImage(bg_image_task)
bg_label_task = Label(task_frame, image=bg_photo_task)
bg_label_task.place(relwidth=1, relheight=1)

question_frame = Frame(root, bg='#dfdaf8')
question_frame.place(relwidth=1, relheight=1)
bg_image_quest = Image.open("Executable Project Code\Images\Questions.png")  
bg_photo_quest = ImageTk.PhotoImage(bg_image_quest)
bg_label_quest = Label(question_frame, image=bg_photo_quest)
bg_label_quest.place(relwidth=1, relheight=1)

end_frame = Frame(root, bg='#dfdaf8')
end_frame.place(relwidth=1, relheight=1)
bg_image_end = Image.open("Executable Project Code\Images\Win screen.png") 
bg_photo_end = ImageTk.PhotoImage(bg_image_end)
bg_label_end = Label(end_frame, image=bg_photo_end)
bg_label_end.place(relwidth=1, relheight=1)

#Buttons--------------------------------------------------------------------------------------------------------------

#Start button
image_button = Image.open("Executable Project Code\Images\Start Button.png")
image_resized = image_button.resize((240,45))
image_photo = ImageTk.PhotoImage(image_resized)
start_button = Button(menu_frame, image=image_photo, borderwidth=0, highlightthickness=0, command=displayMenu)
start_button.place(relx=0.27, rely=0.5, anchor=CENTER)

#Difficulty Buttons
button_easy = Image.open("Executable Project Code\Images\Easy.png")
easy_resized = button_easy.resize((95,43))
easy_photo = ImageTk.PhotoImage(easy_resized)
easy_button = Button(task_frame, image=easy_photo, borderwidth=0, highlightthickness=0, command=lambda: start_game('easy'))
easy_button.place(relx=0.5, rely=0.17, anchor=CENTER)

button_medium = Image.open("Executable Project Code\Images\Medium.png")
medium_resized = button_medium.resize((125,43))
medium_photo = ImageTk.PhotoImage(medium_resized)
medium_button = Button(task_frame, image=medium_photo, borderwidth=0, highlightthickness=0, command=lambda: start_game('medium'))
medium_button.place(relx=0.5, rely=0.5, anchor=CENTER)

button_hard = Image.open("Executable Project Code\Images\Hard.png")
hard_resized = button_hard.resize((95,43))
hard_photo = ImageTk.PhotoImage(hard_resized)
hard_button = Button(task_frame, image=hard_photo, borderwidth=0, highlightthickness=0, command=lambda: start_game('hard'))
hard_button.place(relx=0.5, rely=0.8, anchor=CENTER)

#Exit button to close the app
button_exit = Image.open("Executable Project Code\Images\Exit.png")
exit_resized = button_exit.resize((95,45))
exit_photo = ImageTk.PhotoImage(exit_resized)
exit_button = Button(end_frame, image=exit_photo, borderwidth=0, highlightthickness=0, command=root.quit)
exit_button.place(relx=0.5, rely=0.65, anchor=CENTER)

#Show menu frame first
switch_frame(menu_frame) 
root.mainloop()