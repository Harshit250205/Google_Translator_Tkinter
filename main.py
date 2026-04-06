from tkinter import *
from tkinter import ttk
from googletrans import Translator, LANGUAGES


def filter_lang(event, combobox, data):
    value = event.widget.get().lower()

    if value == "":
        combobox['values'] = data
    else:
        filtered = [item for item in data if value in item.lower()]
        combobox['values'] = filtered

def change(text="type", src="English", dest="Hindi"):
    trans = Translator() 

    try:
        # Convert language name → code
        src_code = next(k for k, v in LANGUAGES.items() if v == src.lower())
        dest_code = next(k for k, v in LANGUAGES.items() if v == dest.lower())

        trans1 = trans.translate(text, src=src_code, dest=dest_code)
        return trans1.text

    except Exception as e:
        return "Error: " + str(e)


def data():
        s = comb_sor.get()
        d = comb_dest.get()
        masg = Sor_txt.get(1.0,END)
        textget = change(text = masg, src = s, dest= d)
        Dest_txt.delete(1.0,END)
        Dest_txt.insert(END,textget)



root = Tk()
root.title("Translator")
root.geometry("600x800")
root.config(bg='grey')

# Heading
lab_txt = Label(root,
                text="..Translator..",
                font=("Times New Roman",60,"bold"),
                bg="ivory",
                fg="black",
                bd=7,
                relief="sunken",
                anchor="center")   # text center
lab_txt.place(x=50, y=20, width=500, height=100) # x and y are the position of the label and width and height are the size of the label

# Source Text 
frame = Frame(root).pack(side=BOTTOM)

# Source Text Label 
lab_txt = Label(root,
                text="!  INPUT BELOW  !",
                font=("Times New Roman",20,"bold"),
                bd=7,
                bg="ivory",
               fg="black",
               relief="sunken",
               anchor="center")   # text center
lab_txt.place(x=190, y=140, width=220, height=50)

# Source Text Box 
Sor_txt = Text(frame,
               font=("Times New Roman",20,"bold"),
               wrap = WORD,
               bg="ivory",
               relief="sunken",
               fg="black",
               insertbackground="black")
Sor_txt.place(x=17, y=200, width=570, height=150)

list_text = sorted(LANGUAGES.values())
search_var = StringVar()


# Style create karo
style = ttk.Style()
style.theme_use('default')
style.configure("TCombobox",
                fieldbackground="white",  
                relief="solid",    
                foreground="black")        
                          

comb_sor = ttk.Combobox(frame, values=list_text)
comb_sor.place(x=50, y=370, width=150, height=50)
comb_sor.set("English")
comb_sor.bind("<KeyRelease>", lambda e: filter_lang(e, comb_sor, list_text))



comb_dest = ttk.Combobox(frame, values=list_text)
comb_dest.place(x=400, y=370, width=150, height=50)
comb_dest.set("English")
comb_dest.bind("<KeyRelease>", lambda e: filter_lang(e, comb_dest, list_text))

button_change =Button(frame,text="Translate...",relief=RAISED,command=data)
button_change.place(x=220, y= 372, width=160, height=45)

lab_txt = Label(root,
                text="!  OUTPUT BELOW  !",
                font=("Times New Roman",20,"bold"),
                bd=7,
                bg="ivory",
                fg="black",
                relief="sunken",
                anchor="center")   # text center
lab_txt.place(x=190, y=450, width=250, height=50)

Dest_txt = Text(frame,
               font=("Times New Roman",20,"bold"),
               wrap = WORD,
               bg="ivory",
               relief="sunken",
               fg="black",
               insertbackground="black")
Dest_txt.place(x=17, y=520, width=570, height=150)



root.mainloop()