

import os

def check_line(list_with_line_elements):
    if len(list_with_line_elements) != 4:

        
        return False
    else:



        return True


# script and functions to read a file and handle errors and exceptions

origin_path = './data/source_data.csv'
destination_path = './data/destination.csv'
error_path = './data/errors.csv'



if os.path.exists(origin_path):
    with open(destination_path, 'w') as dest_file:
        with open(error_path, 'w') as error_file:
            with open(origin_path, 'r') as file:
                print(file.readline())
                w = 0
                for line in file:
                    if w < 10:
                        w = w + 1
                        print(line)
                        line = line.strip()
                        line_list = line.split(sep=',')
                        if check_line(line_list):
                            dest_file.write(line)
                            dest_file.write('\n')
                        else:
                            error_file.write(line)
                            error_file.write('\n')
                        
                    

else:
    raise Exception('The specified file does not exist')