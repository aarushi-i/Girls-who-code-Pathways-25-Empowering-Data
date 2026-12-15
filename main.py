# This code is written in python
# The pandas library is used for data processing and to read data files
import pandas as pd 
#The matplotlib library is used to plot histograms and scatter plots
import matplotlib.pyplot as plt
# The GWCutilities has functions to help format data printed to the console
import GWCutilities as util

# Read a comma separated values (CSV) files into a variable
# as a pandas DataFrame
lwd=pd.read_csv("livwell135.csv")

# Print out the number of rows and columns
#print(lwd.shape)

#  basic colors:
# 'blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black', 'white'

# Add Step 1 code here:
oneCountryBooleanList = lwd["country_name"]== "India"
oneCountryData=lwd.loc[oneCountryBooleanList]
twoCountryBooleanList= lwd["country_name"]=="South Africa"
twoCountryData=lwd.loc[twoCountryBooleanList]
#print(oneCountryData)
#print(twoCountryData)

#Setting 
print("The data taken in this graph shows data from two developing countries South Africa and India. Both are former british colonies and have diverse climates based on where you are in the country.")

#Characters
print("The characters in this are the people who agreed to be part of the database and lived in South Africa and India. The ages are mostly between 15 and 49 years of age")

#Context
print("As shown by the scatter plot below for India when there are more members in the household it takes more time to get drinking water on average. There are two diferent lines for India itself based on the rate of change. However for South Africa there is only one line that has a negative gradient. Contrasting with India, the more members in the family the average time to get drinking water decreases.")

# create a scatter plot
plt.scatter(oneCountryData["HH_women_time_water_mean"],oneCountryData["HD_women_size_mean"],color="blue")
plt.scatter(twoCountryData["HH_women_time_water_mean"],twoCountryData["HD_women_size_mean"],color="green")

# add a title to the plot
plt.title("India(Blue) vs South Africa(Green)")

#Label the x-axis
plt.xlabel("Average time to get to drinking water")

# label the y-axis
plt.ylabel("Average number of household members")

# set the range for the y-axis
plt.ylim(0,10)
plt.xlim(10,25)

# show the plot
plt.show()

#Research Question
print("1.Is there a more even distribution of water resources in South Africa than India. 2.What factor is causing the average time to get drinking water to decrease as members increase in South Africa and how is it different from the factors in India.")
