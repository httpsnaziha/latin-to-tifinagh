from tkinter import Tk,Text,Button,Label,messagebox 

#--------------functions-------------- 
latin_to_tifinagh ={'a': 'ⴰ', 'b': 'ⴱ', 'g': 'ⴳ', 'd': 'ⴷ', 'e': 'ⴻ','f': 'ⴼ',
                    'k': 'ⴽ', 'h': 'ⵀ', 'l': 'ⵍ', 'm': 'ⵎ', 'n': 'ⵏ', 'q': 'ⵇ', 
                    'r': 'ⵔ', 's': 'ⵙ', 't': 'ⵜ', 'w': 'ⵡ', 'y': 'ⵢ', 'z': 'ⵣ',
                    'i': 'ⵉ', 'u': 'ⵓ', } 
def toTifinagh(): 
    latin=latin_textfield.get("1.0", "end").strip() 
    if not latin:
         messagebox.showerror(title="error",message="please enter yor latin text") 
         return 
    result = "".join(latin_to_tifinagh.get(l.lower(), l) for l in latin) 
    tifinagh_textfield.delete("1.0", "end") 
    tifinagh_textfield.insert("1.0", result) 

#---------------Ui------------------ 
label_color="#333333" 
root=Tk() 
root.geometry("600x500") 
root.resizable(False,False) 
root.title("latin to tifinagh") 

root.config(bg="#F5F5F0") 
title_label = Label(root,text="Latin to Tifinagh",font=("sans-serif",30,"bold"),fg="#1E90A3") 
title_label.place(relx=0.26,rely=0.05) 

latin_label=Label(root,text="Latin",font=("sans-serif",15),fg=label_color) 
latin_label.place(relx=0.015,rely=0.15) 

tifinagh_label=Label(root,text="Tifinagh ⵣ",font=("sans-serif",15),fg=label_color) 
tifinagh_label.place(relx=0.015,rely=0.6) 

latin_textfield=Text(root,width=52,height=7,highlightthickness=2,highlightbackground="#E8B923",font=("sans-serif",15)) 
latin_textfield.place(relx=0.015,rely=0.2) 

tifinagh_textfield = Text(root,width=52,height=7,highlightthickness=2,highlightbackground="#E8B923",font=("Noto Sans Tifinagh",15)) 
tifinagh_textfield.place(relx=0.015,rely=0.65) 

convert_btn=Button(root,text="convert",width=15,font=("sans-serif",15),bg="#3C8C5C",fg="white",command=lambda:toTifinagh()) 
convert_btn.place(relx=0.36,rely=0.55) 

root.mainloop()