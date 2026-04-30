import pandas
import random
import datetime as dt
import os
import smtplib
letters = os.listdir("letter_templates")
file  = pandas.read_csv("birthdays.csv").to_dict(orient="records")
my_email = "milosz.nocuc@gmail.com"
my_password ="mtbeervqserlemca"

now=dt.datetime.now()
month = now.month
day = now.day
for liczba in range(2):
    if month == file[liczba]["month"] and day== file[liczba]["day"]:
        random.letter = random.choice(letters)
        with open(f"letter_templates/{random.letter}","r") as data:
            inside = data.read()
            gotowy_list = inside.replace("[NAME]",file[liczba]["name"])
            print(gotowy_list)

        with smtplib.SMTP("smtp.gmail.com", port=587, local_hostname="local_host") as connection:
            connection.starttls()
            connection.login(my_email, my_password)
            connection.sendmail(from_addr=my_email,to_addrs=file[liczba]["email"],msg=f"Subtitle: Happy Birthday\n\n{gotowy_list}")








