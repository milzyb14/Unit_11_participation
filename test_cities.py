"""
test_cities.py
Myles Buchanan
Purpose: A pytest test suite to verify the behvior of the get_formatted_city function in city_functions.py
Date: April 5th 2024
"""

from city_functions import get_formatted_city

def test_city_country():
    formatted = get_formatted_city('santiago', 'chile')
    assert formatted == 'Santiago, Chile'

def test_city_country_population():
    formatted = get_formatted_city('santiago', 'chile', population=5000000)
    assert formatted == 'Santiago, Chile - Population: 5000000'