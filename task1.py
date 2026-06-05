import matplotlib. pyplot as plt
#sample data 
categories = ["Male" , "Female"]
population = [520, 480]
#create bar chart
plt.bar(categories, population)
#Lable and title
plt.title("Population Distribution by Gender ")
plt.xlabel("Gender")
plt.ylabel("population")
#show chart
plt.show()