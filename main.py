from pyscript import display

Title = 'Ramen Nagi'
owner_name = 'Erickson Farillas'
year = 2004
product = ['Butao King', 'Red King', 'Black King', 'Green King', 'Vegan Ramen']
Schedule = 'Open 1:00 am - 3:50am' #string
price = {
    'Butao King' : 790,
    'Red King' : 900,
    'Black King': 900,
    'Vegan Ramen' : 900
}
common_allergens = ("wheat", "soy", "sesame") 
tax_rate = 0.1

display( Title, target="title")
display(f' by {owner_name}', target="owner_name")
display(f' since {year}', target="year")

display(product[0], target="row1col1")
display(f'₱ {price["Butao King"]}', target="row1col2")
display(product[1], target="row2col1")
display(f'₱ {price["Red King"]}', target="row2col2")
display(product[2], target="row3col1")
display(f'₱ {price["Black King"]}', target="row3col2")
display(product[3], target="row4col1")
display(f'₱ {price["Vegan Ramen"]}', target="row4col2")

display(f' Business hours: {Schedule}', target="schedule")