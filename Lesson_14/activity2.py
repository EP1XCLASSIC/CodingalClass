typeweather = input("Enter the weather (sunny or fall): ")

def weather(typeweather):
    if typeweather == "autumn":
        print("The weather is autumn, the leaves are falling from the trees.")
    elif typeweather == "summer":
        print("The weather is summer, the sun is shining brightly.")
    else:
        print("The weather is not applicable for the function.")

weather(typeweather)