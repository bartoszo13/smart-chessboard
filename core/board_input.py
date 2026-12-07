def parse_scan_line(line):
    parts = line.split(",")

    if len(parts) != 65:
        return None

    values = []
    for el in parts:
        try:
            values.append(float(el))
        except ValueError:
            return None

    return tuple(values[1:])