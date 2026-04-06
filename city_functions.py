"""
city_functions.py
Myles Buchanan 
Purpose: A utility function that formats city and country names
        into a single string. 
Date: April 5th 2024
"""


def get_formatted_city(city, country, population=0):
    """Return a neatly formatted city and country name, with optional population if included."""
    return f"{city.title()}, {country.title()}"