import tkinter as tk
from modules.calculator.calculator import open_calculator
from modules.math_toolkit.math_toolkit import open_math_toolkit
root = tk.Tk()
root.title("MathVerse")
root.geometry("900x600")
root.configure(bg="#101827")

heading=tk.Label(root, text="MathVerse", font=("Arial", 32, "bold"), fg="white", bg="#101827")
heading.pack(pady=(50,10))
subtitle=tk.Label(root, text="Explore the world of mathematics", font=("Arial", 14), fg="#AAB8CC", bg="#101827")
subtitle.pack()
card_frame=tk.Frame(root,bg="#101827")
card_frame.pack(pady=35)

card1=tk.Frame(card_frame,bg="#263750",width=300,height=130)
card1.grid_propagate(False)
card1.grid(row=0,column=0,padx=15,pady=12)
tk.Button(card1,text="Calculator",font=("Arial",18,"bold"),fg="white",bg="#263750",command=open_calculator).pack(pady=(25,8))
tk.Label(card1,text="Perform Calculations",font=("Arial",11),fg="#B8C6D9",bg="#263750").pack()

card2=tk.Frame(card_frame,bg="#263750",width=300,height=130)
card2.grid(row=0,column=1,padx=15,pady=12)
card2.grid_propagate(False)
card2.grid(row=0,column=1,padx=15,pady=12)
tk.Button(card2,text="Math Toolkit",font=("Arial",18,"bold"),fg="white",bg="#263750",command=open_math_toolkit).pack(pady=(25,8))
tk.Label(card2,text="Explore mathematical tools",font=("Arial",11),fg="#B8C6D9",bg="#263750").pack()

card3=tk.Frame(card_frame,bg="#263750",width=300,height=130)
card3.grid(row=1,column=0,padx=15,pady=12)
card3.grid_propagate(False)
tk.Button(card3,text="Graph Studio",font=("Arial",18,"bold"),fg="white",bg="#263750").pack(pady=(25,8))
tk.Label(card3,text="Visualize equations",font=("Arial",11),fg="#B8C6D9",bg="#263750").pack()

card4=tk.Frame(card_frame,bg="#263750",width=300,height=130)
card4.grid(row=1,column=1,padx=15,pady=12)
card4.grid_propagate(False)
tk.Label(card4,text="Math Games",font=("Arial",18,"bold"),fg="white",bg="#263750").pack(pady=(25,8))
tk.Label(card4,text="Learn through challenges",font=("Arial",11),fg="#B8C6D9",bg="#263750").pack()

root.mainloop()