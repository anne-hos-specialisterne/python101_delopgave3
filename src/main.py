

import os

# script and functions to read a file and handle errors and exceptions

filepath = './data/source_data.csv'

if os.path.exists(filepath):
    with open(filepath, 'r') as file:
        print(file.readline())