#tkinter for linkedin
from tkinter import *
from tkinter import ttk
#for pop up messages
from tkinter import messagebox

class Feedback:

    def __init__(self, master):

        master.title('Explore California Feedback')#can change the 'tk' in the middle of the title bar of the popped up window
        
        master.resizable(False, False)#avoids the resizing of the window
        master.configure(background = '#e1d8b9')#background colour is brown but others be staying as grey(default)
        self.style = ttk.Style()
        #from below statements every back ground is brown.
        self.style.configure('TFrame', background = '#e1d8b9')
        self.style.configure('TButton', background = '#e1d8b9')
        self.style.configure('TLabel', background = '#e1d8b9', font = ('Ariel', 11))
        self.style.configure('Header.TLabel', background = '#e1d8b9', font = ('Ariel', 18, 'bold'))#for styling of the header 

        
        self.frame_header = ttk.Frame(master)#frame_header is a child in the master window(top level)
        #for this the easiest geometry manager will be the pack() manager.
        self.frame_header.pack()
        
        self.logo = PhotoImage(file = 'tour_logo.gif')
        #these 3 labels are children of header_frame
        ttk.Label(self.frame_header, image = self.logo).grid(row = 0, column = 0, rowspan = 2)
        ttk.Label(self.frame_header, text = "Thanks for Exploring!", style = 'Header.TLabel').grid(row = 0, column = 1)
        ttk.Label(self.frame_header, wraplength = 300,
                  text = ("We're glad you chose Explore California for your recent adventure."
                          "Please tell us what you you thought about the 'Desert to Sea' tour.")).grid(row = 1, column = 1)

        self.frame_content = ttk.Frame(master)#frame_contenct is a child in the master window(top level)
        #for this the easiest geometry manager will be the pack() manager.
        self.frame_content.pack()
        
        #these 3 labels are children of content_frame
        ttk.Label(self.frame_content, text = 'Name:').grid(row = 0, column = 0, padx = 5, sticky = 'sw')
        ttk.Label(self.frame_content, text = 'Email:').grid(row = 0, column = 1, padx = 5, sticky = 'sw')
        ttk.Label(self.frame_content, text = 'Comments:').grid(row = 2, column = 0, padx = 5, sticky = 'sw')
        #entry constructor(to use this for the 'get' method, we need to keep it in a reference)
        #these are inside the frame_content
        self.entry_name = ttk.Entry(self.frame_content, width = 24, font = ('Arial', 10))#
        self.entry_email = ttk.Entry(self.frame_content, width = 24, font = ('Arial', 10))#there is a bug,else we can do font changes at once for entry widgets without seperately typing the code.
        self.text_comments = Text(self.frame_content, width = 50, height = 10, font = ('Arial', 10))#text widget is not a themed tk widget so no 'ttk.'
        #calling 3(2) entries after those widgets have been created beacause those are variables.
        self.entry_name.grid(row = 1, column = 0, padx = 5)
        self.entry_email.grid(row = 1, column = 1, padx = 5)
        self.text_comments.grid(row = 3, column = 0, columnspan = 2, padx = 5)

        ttk.Button(self.frame_content, text = 'Submit', command = self.submit).grid(row = 4, column = 0, padx = 5, sticky = 'e')
        ttk.Button(self.frame_content, text = 'Clear', command = self.clear).grid(row = 4, column = 1, padx = 5, sticky = 'w')
    def submit(self):
        #this how we get the contents entered by the user....
        print('Name: {}'.format(self.entry_name.get()))
        print('Email: {}'.format(self.entry_email.get()))
        print('Comments: {}'.format(self.text_comments.get(1.0, 'end')))
        self.clear()
        messagebox.showinfo(title = "Explore California Feedback", message = "Comments Submitted...Thank You!")

    def clear(self):
        self.entry_name.delete(0, 'end')
        self.entry_email.delete(0,'end')
        #for self.text_comments 0 and 'end' is bit complex. Here's how it's done....
        self.text_comments.delete(1.0, 'end')

def main():
    root = Tk()
    feedback = Feedback(root)
    root.mainloop()

if __name__ == "__main__": main()    
