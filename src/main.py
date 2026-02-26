

import os
import re

def check_email(email_string):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.fullmatch(pattern, email_string) is not None

def check_line(list_with_line_elements):
    if len(list_with_line_elements) != 4: #check for right amount of fields
        print("Number of values on the line is different from four")
        return False
    else:
        try: #check if customer id is an integer 
            int(list_with_line_elements[0])
        except:
            print('customer_id should be an integer')
            return False
        
        try: #check if purchase amount is a number
            float(list_with_line_elements[3])
        except:
            print('purchase amount should be a number')
            return False
        
        #check if email format is correct
        if not check_email(list_with_line_elements[2]):
            print('Email format is not valid')
            return False

        return True


def format_name(name_string):
    original_name = name_string
    name_string = name_string.strip()
    name_string.replace('Mrs.', '')
    name_string.replace('Mr.', '')
    name_string.replace('Miss', '')

    if original_name != name_string:
        print("The name was formatted", name_string)

    return(name_string)


# script and functions to read a file and handle errors and exceptions

origin_path = './data/source_data.csv'
destination_path = './data/destination.csv'
error_path = './data/errors.csv'

if os.path.exists(origin_path):
    with open("./data/test.txt", "w") as test_file:
        with open(destination_path, 'w') as dest_file:
            with open(error_path, 'w') as error_file:
                with open(origin_path, 'r') as file:
                    header = file.readline()
                    dest_file.write(header)
                    error_file.write(header)

                    for line in file:
                        line = line.strip()
                        line_list = line.split(sep=',')
                        if check_line(line_list):
                            test = format_name(line_list[1])
                            test_file.write(test)
                            test_file.write('\n')
                            line_list[1] = test
                            line = ','.join(line_list)

                            dest_file.write(line)
                            dest_file.write('\n')
                        else:
                            error_file.write(line)
                            error_file.write('\n')
                            
                        

else:
    raise Exception('The specified file does not exist')