import serial

def is_data_line(line):
    parts = line.split(",")

    if len(parts) != 6:
        return False
    
    for el in parts:
        try:
            float(el)
        except ValueError:
            print("err: the line is not an data line")
            return False

    return True