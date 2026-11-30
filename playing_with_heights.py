# learning various function of python honestly
height ={
    'BOB': 5.67,
    'Jake': 6.00,
    'Mei': 4.11,
}
ave_height = sum(height.values())/len(height)
tallest_person= max(height, key=height.get)
print(f"The tallest person's height is {tallest_person}.")