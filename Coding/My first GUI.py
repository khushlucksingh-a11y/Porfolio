import tkinter as tk

window = tk.Tk()
window.title("My First GUI")
window.geometry("400x300")

label = tk.Label(window, text="Hello, Tkinter!", font=('Comic Sans MS', 20))
label.pack(pady=20)
label = tk.Label(window, text="This is my first GUI application.", font=('Roboto', 14))
label.pack(pady=10)
def on_click():
	label.config(text="You clicked the button!", font=("Comic Sans MS", 20), bg="red")
button = tk.Button(window, text="Click Me!", command=on_click)
button.pack()
window.mainloop()
