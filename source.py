
#= = = = = = = = = = = = = = IMPORT AREA = = = = = = = = = = = = =  = = = = = 

from tkinter import *
from tkinter import ttk
import tkinter.messagebox


#= = = = = = = = = = = CREATING WINDOW & CONFIGURING IT = = = = = = = = = = = 

window = Tk()

window.geometry('450x450')
window.title('ZipSearch')
window.iconbitmap(r'assets/search.ico')
window.config(background ='cornsilk2')


#= = = = = = = = = = = =  FIRST LABEL CREATED = = = = = = = = = = = = = = = =

text_one = Label(window, text = 'WELCOME  TO  PINCODE  DIRECTORY', font=('Helvetica',13,'bold'))
text_one.config(background = 'cornsilk2')
text_one.pack(pady = 3)

text_two = Label(window, text = 'I N D I A', font=('Helvetica',13, 'bold'))
text_two.config(background = 'cornsilk2')
text_two.pack(pady = 3)

#= = = = = = = = = = MENUBAR & SUBMENUBAR CREATED and CONFIGURED HERE = = = =


menubar = Menu(window)
window.config(menu = menubar)


submenu = Menu(menubar, tearoff = 0)
menubar.add_cascade(label = 'File', menu=submenu)
submenu.add_cascade(label = 'Open')
submenu.add_separator() # to add a line to separate two submenus
submenu.add_cascade(label = 'Exit' , command=window.destroy)

submenu = Menu(menubar, tearoff = 0 )
menubar.add_cascade(label = 'Help', menu=submenu)
submenu.add_cascade(label = 'About')
submenu.add_cascade(label = 'Contact Us')

#= = = = = FIRST PHOTO to display on WINDOW is inserted here = = = = = = = = =

photo_one = PhotoImage(file = 'assets/pic.png')
photo = Label(window, image = photo_one)
photo.pack()


#= = = first FRAME is created in main WINDOW = = = = = = = = = = = = = = = = =

middleframe = Frame(window) 
middleframe.config(background = 'cornsilk2')
middleframe.pack(pady =  21)

label_one = Label(middleframe, text ='Enter Your State               ')
label_one.config(background = 'cornsilk2', pady=7)
label_one.grid(row=0, column=0)
#label_one.pack()

state=StringVar()
entry_one = Entry(middleframe , textvariable=state); #entry_one.pack()
entry_one.grid(row=0 , column=1)
entry_one.focus() # it will by default put the curser in this entrybox




def prefrence(value):
     
     value = combo.get()
     
     global v
     
     v = value
     
     if v == 'Search By PinCode':
          
         new()
         text_box.delete(0.0, 'end')# will clear textbox display everytime we toggle our prefrences.
         
         
     elif v == 'Search By Area':
          
         sew()
         text_box.delete(0.0, 'end')# will clear textbox display everytime we toggle our prefrences.






label = Label(middleframe, text = 'Select Your Prefrence       ')
label.config(bg = 'cornsilk2')
label.grid(row= 1, column = 0, pady=7)
c = ['Search By PinCode', 'Search By Area',]
combo = ttk.Combobox(middleframe, width = 17, values = c, state = 'readonly') # here we can also provide height after width
#combo['values'] = ('select here...' , 'Search By PinCode', 'Search By Town')
#this above line will also give the list in combobox but what i used is more simple method to achieve the same.
combo.grid(row = 1, column= 1)
#combo.current(0) <- it will show the item of the given index on commbobox
combo.set('select here...') # it will show the given text in combobox
combo.bind('<<ComboboxSelected>>', prefrence)

     


     
def new():
  global pincode
  global entry_one
  label_two = Label(middleframe, text ='Enter Your Pincode         ')
  label_two.config(background = 'cornsilk2')
  #label_two.pack()
  label_two.grid(row=2, column=0, pady=7)
  
  pincode=StringVar() # here we can add  IntVar aslo if our  input is integer form 
  entry_one = Entry(middleframe, textvariable=pincode); #entry_two.pack()
  entry_one.grid(row=2, column=1)
  
  

     


def sew():
  global town
  global entry_one
  label_three = Label(middleframe, text ='Enter Your Area                ')
  label_three.config(background = 'cornsilk2')
  #label_three.pack()
  label_three.grid(row=2, column=0, pady=7)

  town=StringVar()
  entry_one = Entry(middleframe, textvariable=town); #entry_two.pack()
  entry_one.grid(row=2, column=1)


  
  
def look():
     
     v=combo.get()
     
     if v =='Search By PinCode':
          
          text_box.delete(0.0, 'end') # it will clera the text box GUI for another output to appear . 
          
          str(state.get()) # print(str(state.get()) <- can use print also but print will print the result on console thats why i removed it so as i want my result only on textbox GUI
          str(pincode.get())

          sentence='Your State     :'+ ' ' + str(state.get()) + '\nYour PinCode   :'+ ' ' + str(pincode.get()) + '\n--------------------------------'
          text_box.insert(0.0,sentence)
          
          p=str(pincode.get())
          
          if p == '110025':
               
               text_box.insert(INSERT, '       :: Your Area ::' + '\n\nJamia' + '\nZakir Nagar')

          elif p=='110069':
               text_box.insert(INSERT, '       :: Your Area ::' + '\n\nJamia Hamdard')

          elif p=='110002':
               text_box.insert(INSERT, '       :: Your Area ::' + '\n\nAjmeri Gate Extension'+'\nAnsari Road'+'\nDarya Ganj'+'\nGandhi Samarak')

          elif p=='110003':
               text_box.insert(INSERT, '       :: Your Area ::' + '\n\nAliganj'+'\nDelhi Hight Court'+'\nGolf Links'+'\nJLN Stadium')

          elif p=='110005':
               text_box.insert(INSERT, '       :: Your Area ::' + '\n\nAnand Parbat'+'\nAnand Nagar'+'\nBank Street'+'\nDesh Bandhu Gupta Road'+'\nGuru Gobind Singh Marg'+'\nIndustrial Area'+'\nJoshi Nagar')

          elif p=='110010':
               text_box.insert(INSERT, '       :: Your Area ::' + '\n\nArmy Base'+'\nAPS Colony'+'\nAF Palam'+'\nBazar Road'+'\nCentral Ordinance'+'\nCental Vehicle'+'\nDepot'+'\nDhaula Kuan'+'\nDelhi Cantt')
     
               
               
          
     elif v =='Search By Area':
          
            text_box.delete(0.0, 'end')
          
            str(state.get())
            str(town.get())
          
            sen='Your State     :'+ ' ' + str(state.get()) + '\nYour Area      :'+ ' ' + str(town.get()) + '\n--------------------------------'
            text_box.insert(0.0,sen)
            
            t = str(town.get())

            if t == 'JAMIA' or t == 'jamia':
                 text_box.insert(INSERT, '       :: Your PinCode ::' + '\n\n  110025')
               
               
          

#= = = = MIDDLEFRAME ends here = = = = = = = = = = = = = = = = = = = = = = = = = = = = =



#= = = = my output display box is created in the main WINDOW = = = = = = = =

text_box = Text(window, width = 32,height = 13) #disable -> will disable us to write anything into the display textbox
text_box.pack()

#btn = Button(middleframe, text = 'OK', command = prefrence)
#btn.grid(row= 1, column =2)


#= = = = LOWERFRAME is created = = = = = = = = = = = = = = = = = = =    

lowerframe = Frame(window)
lowerframe.config(background = 'cornsilk2')
lowerframe.pack(pady=17)


def refresh():

     
     text_box.delete(0.0, 'end')# these will clera the textbox as well as entry also
     entry_one.delete(0,'end')
     entry_one.delete(0,'end')
     entry_one.delete(0,'end')
     combo.set('select here...')
     #entry_two.delete(0,'end')
     #entry_three.delete(0,'end')
     
     
def Quit():
     q = tkinter.messagebox.askyesno('Quit', 'Do You Really Wanna Quit....?')
     if q == True:
          window.destroy()
          

search_image = PhotoImage(file ='assets/lookup.png')
search_button = Button(lowerframe, image = search_image, command=look)
search_button.grid(row = 0 , column = 8, pady=13)
            

photo_two = PhotoImage(file = 'assets/black.png')
photo = Button(lowerframe, image = photo_two, command=refresh)
photo.grid(row = 1, column = 7, padx = 23, pady= 15)  #side = LEFT ,padx = 47

photo_three = PhotoImage(file = 'assets/red.png')
photo = Button(lowerframe, image = photo_three, command = Quit)
photo.grid(row = 1, column = 9, padx = 23, pady=15)


#= = = = = STATUSBAR at the bottom is created here = = = = = = = =

statusbar = Label(window, text='Welcome To ZipWorld' , anchor=W)
statusbar.config(background = 'snow')
statusbar.pack(side=BOTTOM , fill= X)



#= = == = = = = main WINDOW's closing or closing of entire code = = = = = = = =

window.mainloop()
