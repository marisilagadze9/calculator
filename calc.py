import tkinter as tk

root=tk.Tk()
root.title("calculator")
root.geometry("400x500")

t1=tk.StringVar()
textbox=tk.Entry(textvariable=t1,width=22,font=("Arial",18),justify="right",bd=8)
t1.set("")

textbox.grid(row=0,column=0,columnspan=4)



b1=tk.Button(root,text="1",width=5,height=2,command=lambda:textbox.insert(tk.END,"1"))
b2=tk.Button(root,text="2",width=5,height=2,command=lambda:textbox.insert(tk.END,"2"))
b3=tk.Button(root,text="3",width=5,height=2,command=lambda:textbox.insert(tk.END,"3"))
b4=tk.Button(root,text="4",width=5,height=2,command=lambda:textbox.insert(tk.END,"4"))
b5=tk.Button(root,text="5",width=5,height=2,command=lambda:textbox.insert(tk.END,"5"))
b6=tk.Button(root,text="6",width=5,height=2,command=lambda:textbox.insert(tk.END,"6"))
b7=tk.Button(root,text="7",width=5,height=2,command=lambda:textbox.insert(tk.END,"7"))
b8=tk.Button(root,text="8",width=5,height=2,command=lambda:textbox.insert(tk.END,"8"))
b9=tk.Button(root,text="9",width=5,height=2,command=lambda:textbox.insert(tk.END,"9"))
b0=tk.Button(root,text="0",width=5,height=2,command=lambda:textbox.insert(tk.END,"0"))



def calculate():
    try:
        ans=eval(textbox.get())
        textbox.delete(0,tk.END)
        textbox.insert(tk.END,ans)
    except:
        textbox.delete(0,tk.END)
        textbox.insert(tk.END,"error")


def clear():
    textbox.delete(0,tk.END)

def back():
    curr=textbox.get()
    textbox.delete(0,tk.END)
    textbox.insert(0,curr[:-1])


mimateba=tk.Button(root,text="+",width=5,height=2,command=lambda:textbox.insert(tk.END,"+"))
gamokleba=tk.Button(root,text="-",width=5,height=2,command=lambda:textbox.insert(tk.END,"-"))
gamravleba=tk.Button(root,text="*",width=5,height=2,command=lambda:textbox.insert(tk.END,"*"))
gayofa=tk.Button(root,text="/",width=5,height=2,command=lambda:textbox.insert(tk.END,"/"))
marcx_frchxili=tk.Button(root,text="(",width=5,height=2,command=lambda:textbox.insert(tk.END,"("))
marj_frchxili=tk.Button(root,text=")",width=5,height=2,command=lambda:textbox.insert(tk.END,")"))
tolia=tk.Button(root,text="=",width=5,height=2,command=calculate)
c=tk.Button(root,text="C",width=5,height=2,command=clear)
bac=tk.Button(root,text="x",width=5,height=2,command=back)
wertili=tk.Button(root,text=".",width=5,height=2,command=lambda:textbox.insert(tk.END,"."))


b7.grid(row=1,column=0,pady=10)
b8.grid(row=1,column=1)
b9.grid(row=1,column=2)
gayofa.grid(row=1,column=3)

b4.grid(row=2,column=0,pady=10)
b5.grid(row=2,column=1)
b6.grid(row=2,column=2)
gamravleba.grid(row=2,column=3)

b1.grid(row=3,column=0,padx=10)
b2.grid(row=3,column=1)
b3.grid(row=3,column=2)
gamokleba.grid(row=3, column=3)

b0.grid(row=4,column=0,pady=10)
wertili.grid(row=4,column=1)
tolia.grid(row=4,column=2)
mimateba.grid(row=4,column=3)

c.grid(row=5,column=0,pady=10)
bac.grid(row=5,column=1)
marcx_frchxili.grid(row=5,column=2)
marj_frchxili.grid(row=5,column=3)


root.mainloop()