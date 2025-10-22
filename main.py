from tkinter import *

def add_shape():
    w = Toplevel(root)
    w.title("Фигура")

    row1 = Frame(w); row1.pack(padx=6, pady=3)
    Label(row1, text="x1").pack(side=LEFT)
    e1 = Entry(row1, width=6); e1.pack(side=LEFT, padx=4)
    Label(row1, text="y1").pack(side=LEFT)
    e2 = Entry(row1, width=6); e2.pack(side=LEFT, padx=4)

    row2 = Frame(w); row2.pack(padx=6, pady=3)
    Label(row2, text="x2").pack(side=LEFT)
    e3 = Entry(row2, width=6); e3.pack(side=LEFT, padx=4)
    Label(row2, text="y2").pack(side=LEFT)
    e4 = Entry(row2, width=6); e4.pack(side=LEFT, padx=4)

    var = IntVar(); var.set(0)
    Radiobutton(w, text="Прямоугольник", variable=var, value=0).pack(padx=8)
    Radiobutton(w, text="Овал", variable=var, value=1).pack(padx=8)

    def draw():
        x1 = int(e1.get()); y1 = int(e2.get())
        x2 = int(e3.get()); y2 = int(e4.get())
        if var.get() == 0:
            canvas.create_rectangle(x1, y1, x2, y2)
        else:
            canvas.create_oval(x1, y1, x2, y2)
        w.destroy()

    Button(w, text="Нарисовать", command=draw).pack(pady=6)

root = Tk()
root.title("Прямовал")

canvas = Canvas(root, width=360, height=280, bg="white")
canvas.pack()

Button(root, text="Добавить фигуру", command=add_shape).pack(side=BOTTOM, fill=X)

root.mainloop()
