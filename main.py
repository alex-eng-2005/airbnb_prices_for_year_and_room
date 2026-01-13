import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

#Sets up our df  
df = pd.read_csv("airbnb/Airbnb_Open_Data.csv", low_memory=False)
df = df[["Construction year", "room type", "price"]]
df = df.dropna()
arr = []
pricesConst = {}
pricesRoom = {}
average = {}
average2 = {}
total = []
total2 = []

#Calculates all the prices with the construction
for key, value in df["price"].items():
    #Construction
    construction = int(df.loc[key, "Construction year"])
    #Room type
    room = str(df.loc[key, "room type"])
    #Price
    price = int(str(value).replace("$", "").replace(",",""))
    
    #Calculates the prices
    pricesConst[construction] = price if construction not in pricesConst else pricesConst[construction] + price
    #Calculates the room
    pricesRoom[room] = price if room not in pricesRoom else pricesRoom[room] + price
    #Calculates the average per 
    average[construction] = 1 if construction not in average else average[construction] + 1
    #Calculates the average per room
    average2[room] = 1 if room not in average2 else average2[room] + 1
    

#Calculates the prices
for key, value in pricesConst.items():
    total.append([key, round(value / average[key], 3)])

#Calculates for room
for key, value in pricesRoom.items():
    total2.append([key, round(value / average2[key], 2)])
    
#Calculates the total of which 
total = sorted(total, key=lambda key: key[0])
x_axis = np.array([x[0] for x in total])
y_axis = np.array([y[1] for y in total])

x_axis2 = np.array([x[0] for x in total2])
y_axis2 = np.array([y[1] for y in total2])

#Sub plot
figure, axes = plt.subplots(1,2)

#Does the first plot
axes[0].plot(x_axis, y_axis, marker="*", markersize=10, color="blue")
axes[0].set_title("Average prices per year")
axes[0].set_xticks(x_axis)
axes[0].tick_params(axis="x", rotation=270)

#Bar graph
axes[1].bar(x_axis2, y_axis2, width=0.4, color="green")
axes[1].set_xticks(x_axis2)
axes[1].tick_params(axis="x", rotation=45)
axes[1].set_title("Accomdations by ")

#Tight layout
plt.tight_layout()
#Shows the grpah
plt.show()