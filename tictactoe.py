from tkinter import *
window=Tk()
window.geometry('300x300')

#labelwelcome=Label(window,text='welcome',foreground='black',background='red',width=100,height=5)
#labelwelcome.grid(row=0,column=0)

#buttonsp=Button(window,text='single player',background='red',width=100,height=5,fg='black')
#buttonsp.grid(row=1,column=0)

# buttonmp=Button(window,text='multiplayer',background='red',width=100,height=5,fg='black')
# buttonmp.grid(row=2,column=0)

# buttonexit=Button(window,text='exit',background='red',width=100,height=5,command=exit,fg='black')
# buttonexit.grid(row=3,column=0)

class tictactoe():
    def __init__(self,window):
        self.window=window
        self.window.title('tictactoe')
        self.board=['']*9 #or ['','','','','','','','','']
        self.buttons=[]
        self.currentplayer='x'
        self.creatingbutton()
    def makemove(self,i):
        if self.board[i]=='':
            self.board[i]=self.currentplayer
    




    def creatingbutton(self):
        for i in range(0,9):
            btn=Button(self.window,width=10,height=5,font='Tahoma',command=lambda i=i: self.makemove(i))
            btn.grid(row=i//3,column=i%3)
            self.buttons.append(btn)
#creating an object
tictactoe2=tictactoe(window)




window.mainloop()