import tkinter as tk
import tkinter.ttk as ttk
import requests
def data_get():
    city = city_name.get()
    data = requests.get("https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=ce1eef2b3c088c10b49442b39668fcc4").json()
    w_label1.config(text=data["weather"][0]["main"])
    wb_label1.config(text=data["weather"][0]["description"])
    temp_label1.config(text=str(data["main"]["temp"] - 273.15))
    pressure_label1.config(text=data["main"]["pressure"])

win = tk.Tk()
win.title("wescub tech")
win.config(bg="violet")
win.geometry("500x570")

name_label = tk.Label(win,text="Wescub weather app",
                 font=("Time New Roman",30,"bold"))
name_label.place(x=25,y=50,height=50,width=450)
list_name =["Andhra Pradesh","Arunachal Pradesh ","Assam","Bihar","Chhattisgarh","Goa","Gujarat","Haryana","Himachal Pradesh","Jammu and Kashmir","Jharkhand","Karnataka","Kerala","Madhya Pradesh","Maharashtra","Manipur","Meghalaya","Mizoram","Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana","Tripura","Uttar Pradesh","Uttarakhand","West Bengal","Andaman and Nicobar Islands","Chandigarh","Dadra and Nagar Haveli","Daman and Diu","Lakshadweep","National Capital Territory of Delhi","Puducherry"]

city_name = tk.StringVar()
com =ttk.Combobox(win,text="Wescub weather app",values=list_name,
                  font=("Time New Roman",20,"bold"),textvariable=city_name)
com.place(x=25,y=120,height=50,width=450)


w_label = tk.Label(win,text=" weather climate",
                  font=("Time New Roman",20))
w_label.place(x=20,y=260,height=50,width=200)

w_label1 = tk.Label(win,text=" ",
                  font=("Time New Roman",20))
w_label1.place(x=250,y=260,height=50,width=200)


wb_label = tk.Label(win,text=" weather description",
                  font=("Time New Roman",17))
wb_label.place(x=20,y=330,height=50,width=200)

wb_label1 = tk.Label(win,text=" ",
                  font=("Time New Roman",17))
wb_label1.place(x=250,y=330,height=50,width=200)

temp_label = tk.Label(win,text="Temperature",
                  font=("Time New Roman",17))
temp_label.place(x=20,y=410,height=50,width=200)

temp_label1 = tk.Label(win,text="",
                  font=("Time New Roman",17))
temp_label1.place(x=250,y=410,height=50,width=200)

pressure_label = tk.Label(win,text="pressure",
                  font=("Time New Roman",20))
pressure_label.place(x=20,y=480,height=50,width=200)

pressure_label1 = tk.Label(win,text="",
                  font=("Time New Roman",20))
pressure_label1.place(x=250,y=480,height=50,width=200)


done_button = tk.Button(win,text="Done",
                  font=("Time New Roman",20,"bold"),command=data_get)
done_button.place(y=190,height=50,width=100,x=200)

win.mainloop()