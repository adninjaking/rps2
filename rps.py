from tkinter import *
from tkinter.font import Font
import random

playerscore=0
computerscore=0
options=[("rock",1),("paper",2),("scissors",3)]



def computerwins():
    global computerscore,playerscore
    computerscore=computerscore+1
    winnerlabel.config(text="computer score:  "+str(computerscore))
    scorelabel.config(text="player score:  "+str(playerscore))

gamewindow=Tk()
gamewindow.title("rock paper scissors game")
gamewindow.geometry("700x300")
appfont = Font(size = 12)



gametitle = Label(text = 'rock paper scissors', font=Font(size=20), fg ='brown')
gametitle.pack()

winnerlabel = Label(text = 'lets start the Game...', font=Font(size=15), fg ='green',pady = 8)
winnerlabel.pack()

inputframe = Frame(gamewindow)
inputframe.pack()

playeroption = Label(inputframe,text = 'your options:', fg ='green')
playeroption.grid(row=0, column =  0 ,padx = 8)


rockbtn = Button(inputframe,text="Rock",fg = "black",bg="light blue",bd=0,width = 15)
rockbtn.grid(row =1,column = 1,padx=8,pady=5)

scissorbtn = Button(inputframe,text="scissor",fg = "black",bg="light blue",bd=0,width = 15)
scissorbtn.grid(row =1,column = 3,padx=8,pady=5)

paperbtn = Button(inputframe,text="paper",fg = "black",bg="light blue",bd=0,width = 15)
paperbtn.grid(row =1,column = 2,padx=8,pady=5)

scorelabel = Label(inputframe,text = 'score :', font=appfont, fg ='grey')
scorelabel.grid(row=2 , column=0)


playerchoicelabel = Label(inputframe,text = 'you selected : ---', font=appfont, )
playerchoicelabel.grid(row=3 , column=1, padx = 8, pady=5)


computerscorelabel = Label(inputframe,text = 'computer score :', font=appfont, fg ='grey')
computerscorelabel.grid(row=5 , column=1)


playerchoicelabel = Label(inputframe,text = 'computer selected : ---', font=appfont, )
playerchoicelabel.grid(row=4 , column=1, padx = 8, pady=5)

gamewindow.mainloop()




