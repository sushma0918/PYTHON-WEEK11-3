#24331A05G8
import tkinter as tk
root = tk.Tk()
frame1 = tk.Frame(root)
frame1.pack()
frame2 = tk.Frame(root)
frame2.pack()
tk.Label(frame1, text="Grid").grid(row=0, column=0)
tk.Label(frame2, text="Pack").pack()
root.mainloop()