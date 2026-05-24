import tkinter as tk
from tkinter import ttk, messagebox



def met_val(i):
    if i == "Light":
        return 2.5
    elif i == "Medium":
        return 5.0
    elif i == "Hard":
        return 7.0
    
    else:
        raise ValueError("Invalid intensity.")



def cal(w, m, i):

    
    if w <= 0:
        raise ValueError("Weight must be greater than 0.")

    if m <= 0:
        raise ValueError("Minutes must be greater than 0.")

    met = met_val(i)
    c = met * 3.5 * w / 200 * m
    return round(c, 1)





def week(g, d, n=1):
    if d < 1 or d > 7:
        raise ValueError("Workout days must be between 1 and 7.")


    if n > d:
        return []

    if g == "Fat Loss":
        if n % 2 == 1:
            a = "Day " + str(n) + ": Cardio and core training"
        else:
            a = "Day " + str(n) + ": Light strength training"


    elif g == "Muscle Gain":
        if n % 2 == 1:
            a = "Day " + str(n) + ": Upper body strength training"
        else:
            a = "Day " + str(n) + ": Lower body strength training"


    else:
        raise ValueError("Invalid goal.")


    return [a] + week(g, d, n + 1)


def food(g):
    if g == "Fat Loss":
        return [
            "Eat balanced meals.",
            "Choose vegetables, fruit, and protein.",
            "Drink enough water.",
            "Avoid extreme dieting."
        ]



    if g == "Muscle Gain":
        return [
            "Eat enough protein.",
            "Do not skip meals.",
            "Support training with balanced food.",
            "Sleep and recover well."
        ]



    raise ValueError("Invalid goal.")




def plan(g, d, w, m, i):
    met = met_val(i)
    ce = cal(w, m, i)
    cw = round(ce * d, 1)

    wp = week(g, d)
    ft = food(g)

    lines = []
    lines.append("========== FITNESS PLAN ==========")
    lines.append("")
    lines.append("Goal: " + g)
    lines.append("Weight: " + str(w) + " kg")
    lines.append("Workout days per week: " + str(d))
    lines.append("Minutes per workout: " + str(m))
    lines.append("Intensity: " + i)
    lines.append("")
    lines.append("---------- Calories Estimate ----------")
    lines.append("Calculation method: MET formula")
    lines.append("MET value: " + str(met))
    lines.append("Formula: MET x 3.5 x weight / 200 x minutes")
    lines.append("Calories burned each workout: " + str(ce) + " kcal")
    lines.append("Calories burned per week: " + str(cw) + " kcal")
    lines.append("")
    lines.append("---------- Workout Plan ----------")


    for x in wp:
        if x == "":
            continue
        lines.append("- " + x)


    lines.append("")
    lines.append("---------- Food Tips ----------")


    for x in ft:
        lines.append("- " + x)


    lines.append("")
    lines.append("---------- Reminder ----------")
    lines.append("- This is only a simple estimate.")
    lines.append("- The calories are estimated by the MET method.")
    lines.append("- Train safely and rest well.")
    lines.append("- Do not use extreme dieting.")


    return lines




def save_file(fn, lines):
    f = open(fn, "w", encoding="utf-8")

    for x in lines:
        f.write(x + "\n")

    f.close()



def read_file(fn):
    f = open(fn, "r", encoding="utf-8")
    txt = f.read()
    f.close()
    return txt



cp = []



def draw(g, d, w, m, i, ce, cw):
    box.delete("all")
    bar.delete("all")

    met = met_val(i)


    box.create_rectangle(0, 0, 360, 500, fill="#F7FAFC", outline="")




    box.create_text(
        180, 35,
        text="Fitness Dashboard",
        font=("Arial", 18, "bold"),
        fill="#1B4965"
    )



    box.create_rectangle(30, 70, 330, 170, fill="white", outline="#DDE7EE", width=2)
    box.create_text(180, 95, text=g, font=("Arial", 16, "bold"), fill="#E67E22")
    box.create_text(
        180, 125,
        text="Days: " + str(d) + "    Minutes: " + str(m),
        font=("Arial", 10),
        fill="#333333"
    )
    box.create_text(
        180, 150,
        text="Weight: " + str(w) + " kg    Intensity: " + i,
        font=("Arial", 10),
        fill="#333333"
    )

    box.create_oval(155, 205, 205, 255, fill="#FAD7A0", outline="")
    box.create_line(180, 255, 180, 320, fill="#1B4965", width=8)
    box.create_line(180, 280, 130, 305, fill="#1B4965", width=6)
    box.create_line(180, 280, 230, 305, fill="#1B4965", width=6)
    box.create_line(180, 320, 145, 375, fill="#1B4965", width=7)
    box.create_line(180, 320, 215, 375, fill="#1B4965", width=7)

    box.create_line(95, 410, 265, 410, fill="#2C3E50", width=8)
    box.create_rectangle(65, 385, 90, 435, fill="#34495E", outline="")
    box.create_rectangle(270, 385, 295, 435, fill="#34495E", outline="")
    box.create_rectangle(95, 395, 115, 425, fill="#566573", outline="")
    box.create_rectangle(245, 395, 265, 425, fill="#566573", outline="")



    box.create_rectangle(30, 455, 330, 490, fill="#DDE7EE", outline="")
    box.create_text(
        180, 463,
        text="Based on MET formula",
        font=("Arial", 9, "bold"),
        fill="#1B4965"
    )
    box.create_text(
        180, 480,
        text="MET: " + str(met) + "   Each: " + str(ce) + " kcal   Week: " + str(cw) + " kcal",
        font=("Arial", 8, "bold"),
        fill="#333333"
    )


    bar.create_rectangle(0, 0, 360, 95, fill="white", outline="")
    bar.create_text(
        180, 15,
        text="Weekly Calories Progress",
        font=("Arial", 11, "bold"),
        fill="#1B4965"
    )


    bar.create_rectangle(40, 35, 320, 55, fill="#D6EAF8", outline="")
    mx = 1000

    if cw > mx:
        cw = mx


    fw = 280 * cw / mx
    bar.create_rectangle(40, 35, 40 + fw, 55, fill="#58D68D", outline="")

    sx = 60


    for n in range(1, 10):
        if n > 7:
            break

        x = sx + (n - 1) * 40


        if n > d:
            c = "#D5DBDB"
            bar.create_oval(x - 12, 70, x + 12, 94, fill=c, outline="")
            bar.create_text(x, 82, text=str(n), font=("Arial", 8), fill="#333333")
            continue


        c = "#58D68D"
        bar.create_oval(x - 12, 70, x + 12, 94, fill=c, outline="")
        bar.create_text(x, 82, text=str(n), font=("Arial", 8), fill="#333333")



def go():
    global cp


    try:
        g = gv.get()
        d = int(de.get())
        w = float(we.get())
        m = int(me.get())
        i = iv.get()


        cp = plan(g, d, w, m, i)


        out.config(state="normal")
        out.delete("1.0", tk.END)


        for x in cp:
            out.insert(tk.END, x + "\n")

        out.config(state="disabled")


        ce = cal(w, m, i)
        cw = round(ce * d, 1)


        draw(g, d, w, m, i, ce, cw)


        sv.set("Plan generated successfully. Calories are based on MET formula.")


    except ValueError as e:
        messagebox.showerror("Input Error", str(e))
        sv.set("Error: please check your input.")





def save_now():
    if len(cp) == 0:
        messagebox.showerror("Error", "Please generate a plan first.")
        return

    save_file("fitness_plan.txt", cp)
    sv.set("Saved to fitness_plan.txt")
    messagebox.showinfo("Saved", "Your plan has been saved to fitness_plan.txt")



def load_now():
    try:
        txt = read_file("fitness_plan.txt")

        out.config(state="normal")
        out.delete("1.0", tk.END)
        out.insert(tk.END, txt)
        out.config(state="disabled")

        sv.set("Loaded from fitness_plan.txt")

    except FileNotFoundError:
        messagebox.showerror("Error", "No saved file found.")
        sv.set("No saved file found.")



def clear_all():
    global cp

    cp = []

    out.config(state="normal")
    out.delete("1.0", tk.END)
    out.insert(tk.END, "Your plan will appear here.")
    out.config(state="disabled")

    box.delete("all")
    bar.delete("all")

    empty()
    sv.set("Cleared.")



def empty():
    box.create_rectangle(0, 0, 360, 500, fill="#F7FAFC", outline="")
    box.create_text(
        180, 220,
        text="Generate a plan first",
        font=("Arial", 16, "bold"),
        fill="#1B4965"
    )
    box.create_text(
        180, 255,
        text="Your visual dashboard will appear here.",
        font=("Arial", 10),
        fill="#566573"
    )

    bar.create_rectangle(0, 0, 360, 95, fill="white", outline="")
    bar.create_text(
        180, 45,
        text="Progress bar will appear here.",
        font=("Arial", 10),
        fill="#566573"
    )



app = tk.Tk()


app.title("Fitness Planner")
app.geometry("1050x730")
app.configure(bg="#EEF3F7")


st = ttk.Style()
st.theme_use("clam")


st.configure(
    "TButton",
    font=("Arial", 10),
    padding=7
)


st.configure(
    "Main.TButton",
    font=("Arial", 11, "bold"),
    padding=8
)


st.configure(
    "TCombobox",
    padding=5
)



top = tk.Frame(app, bg="#2E86AB", height=90)
top.pack(fill="x")


t1 = tk.Label(
    top,
    text="Healthy Fitness Planner",
    font=("Arial", 24, "bold"),
    bg="#2E86AB",
    fg="white"
)
t1.pack(pady=(15, 0))


t2 = tk.Label(
    top,
    text="Choose Fat Loss or Muscle Gain, estimate calories with MET, save files, and use recursion.",
    font=("Arial", 10),
    bg="#2E86AB",
    fg="white"
)

t2.pack(pady=(3, 10))


main = tk.Frame(app, bg="#EEF3F7")
main.pack(fill="both", expand=True, padx=20, pady=20)


main.columnconfigure(0, weight=1)
main.columnconfigure(1, weight=2)
main.columnconfigure(2, weight=1)
main.rowconfigure(0, weight=1)


left = tk.Frame(main, bg="white")
left.grid(row=0, column=0, sticky="nsew", padx=(0, 15))


lt = tk.Label(
    left,
    text="Your Information",
    font=("Arial", 16, "bold"),
    bg="white",
    fg="#1B4965"
)
lt.pack(pady=(20, 10))


gv = tk.StringVar()
gv.set("Fat Loss")

iv = tk.StringVar()
iv.set("Medium")



def lab(txt):
    l = tk.Label(
        left,
        text=txt,
        font=("Arial", 10, "bold"),
        bg="white",
        fg="#333333",
        anchor="w"
    )
    l.pack(fill="x", padx=25, pady=(10, 3))



lab("Choose your goal:")
gb = ttk.Combobox(
    left,
    textvariable=gv,
    values=["Fat Loss", "Muscle Gain"],
    state="readonly"
)
gb.pack(fill="x", padx=25)



lab("Workout days per week, 1 to 7:")
de = ttk.Entry(left)
de.pack(fill="x", padx=25)
de.insert(0, "4")


lab("Body weight in kg:")
we = ttk.Entry(left)
we.pack(fill="x", padx=25)
we.insert(0, "60")




lab("Minutes per workout:")
me = ttk.Entry(left)
me.pack(fill="x", padx=25)
me.insert(0, "35")


lab("Exercise intensity:")
ib = ttk.Combobox(
    left,
    textvariable=iv,
    values=["Light", "Medium", "Hard"],
    state="readonly"
)
ib.pack(fill="x", padx=25)


bf = tk.Frame(left, bg="white")
bf.pack(fill="x", padx=25, pady=25)


b1 = ttk.Button(
    bf,
    text="Generate Plan",
    command=go,
    style="Main.TButton"
)
b1.pack(fill="x", pady=5)


b2 = ttk.Button(
    bf,
    text="Save Plan",
    command=save_now
)
b2.pack(fill="x", pady=5)


b3 = ttk.Button(
    bf,
    text="Load Saved Plan",
    command=load_now
)
b3.pack(fill="x", pady=5)

b4 = ttk.Button(
    bf,
    text="Clear",
    command=clear_all
)
b4.pack(fill="x", pady=5)


mid = tk.Frame(main, bg="white")
mid.grid(row=0, column=1, sticky="nsew", padx=(0, 15))

mid.rowconfigure(1, weight=1)
mid.columnconfigure(0, weight=1)


mt = tk.Label(
    mid,
    text="Generated Plan",
    font=("Arial", 16, "bold"),
    bg="white",
    fg="#1B4965"
)
mt.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 10))


tf = tk.Frame(mid, bg="white")
tf.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))


tf.rowconfigure(0, weight=1)
tf.columnconfigure(0, weight=1)


out = tk.Text(
    tf,
    font=("Consolas", 11),
    bg="#F7FAFC",
    fg="#222222",
    wrap="word",
    bd=0,
    padx=15,
    pady=15
)
out.grid(row=0, column=0, sticky="nsew")


sb = ttk.Scrollbar(tf, command=out.yview)
sb.grid(row=0, column=1, sticky="ns")



out.config(yscrollcommand=sb.set)
out.insert(tk.END, "Your plan will appear here.")
out.config(state="disabled")



right = tk.Frame(main, bg="white")
right.grid(row=0, column=2, sticky="nsew")


rt = tk.Label(
    right,
    text="Visual Page",
    font=("Arial", 16, "bold"),
    bg="white",
    fg="#1B4965"
)



rt.pack(pady=(20, 10))

box = tk.Canvas(
    right,
    width=360,
    height=500,
    bg="#F7FAFC",
    highlightthickness=0
)


box.pack(padx=15, pady=(0, 10))

bar = tk.Canvas(
    right,
    width=360,
    height=95,
    bg="white",
    highlightthickness=0
)
bar.pack(padx=15, pady=(0, 15))

sv = tk.StringVar()

sv.set("Ready.")

sbar = tk.Label(
    app,
    textvariable=sv,
    bg="#DDE7EE",
    fg="#333333",
    anchor="w",
    font=("Arial", 9)
)
sbar.pack(fill="x", side="bottom")



empty()


app.mainloop()
