from langchain.tools import tool

def monthly_charges(place):
    location=place.lower().replace(" ","")
    if location=="greaternoida":
        return 2500
    else:
        return 3500

#create bus tool

@tool
def calculate_bus_charges(place:str)->int:
    """calculate bus charges for a place"""
    return monthly_charges(place)

@tool 
def calculate_cab_charges(place:str)->int:
    """calculate cab charges for a place"""
    return monthly_charges(place)

@tool 
def campus_information():
    """return campus information associated with a place"""
    return "Greater Noida"