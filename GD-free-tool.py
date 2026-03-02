from tkinter import  *
from tkinter import messagebox
from tkinter.messagebox import *
import webbrowser

class APPlication(Frame):
    def __init__(self,master):
        Frame.__init__(self,master)
        self.master = master
        self.pack(fill=BOTH, expand=YES)
        self.createWidget()

    def createWidget(self):
        Label(self,text='请输入视频网址:').grid(row=5,column=0,pady=30,padx=20, sticky=W)
        self.v1 = StringVar()
        Entry(self,textvariable=self.v1,width=30).grid(row=5,column=1,sticky=W, pady=30)
        Button(self,text='清空',command=self.deletetext).grid(row=5,column=2,sticky=W,padx=20)
        Button(self,text='爱奇艺',width=7,height=2,command=self.selectaq).grid(row=6,column=0,padx=10)
        Button(self,text='腾讯视频',width=7,height=2,command=self.Tencent).grid(row=6,column=1,padx=10)
        Button(self,text='优酷视频',width=7,height=2,command=self.youku).grid(row=6,column=2,padx=10)
        Button(self,text='播放VIP视频',width=7,height=2,command=self.freevideo).grid(row=7,column=0,padx=10)
        Button(self,text='退出',width=7,height=2,command=root.destroy).grid(row=7,column=1,padx=10)
        Button(self,text='介绍',width=7,height=2,command=self.introduce).grid(row=7,column=2,padx=10)
        # Label(self,text='您需要将选中的视频链接复制到输入框内，并点击播放，您就可以进行免费观影').grid(row=8,column=0)
    def deletetext(self):
        self.v1.set('')

    def introduce(self):
        messagebox.showinfo('GD-free-tool','大家好，我们是GD(Gery Dove)，您可以叫我们GD，最近我们编写出来一款新型程序，用来破解各大收费的观影网站，使用这个程序您可以免费观看电影，电视剧等等，此程序保证不会携带各种恶意程序，请放心使用此程序，我们这次小试牛刀，希望得到大家的支持，您的支持是我们的动力，在这里祝您观影愉快！祝您好运!')
        messagebox.showinfo('GD-tool-attention','您仅仅需要将您想要管看的视频链接复制到此软件的输入框内，并点击播放，您就可以进行免费观影！')
    def selectaq(self):
        webbrowser.open_new_tab('https://www.iqiyi.com/')

    def Tencent(self):
        webbrowser.open_new_tab('https://v.qq.com/')

    def youku(self):
        webbrowser.open_new_tab('https://www.youku.com/')

    def freevideo(self):
        video = self.v1.get()
        webbrowser.open_new_tab('https://jx.xmflv.cc/?url=' + video)

if __name__ == '__main__':
    root = Tk()
    root.title('GD-free-tool')
    root.geometry('500x300+200+200')
    app = APPlication(master=root)
    root.mainloop()