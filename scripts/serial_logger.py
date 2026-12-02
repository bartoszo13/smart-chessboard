import argparse
import os
import time
import serial
from datetime import datetime

def is_data_line(line):
    parts = line.split(",")

    if len(parts) != 6:
        return False
    
    for el in parts:
        try:
            float(el)
        except ValueError:
            return False

    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", default="COM4")
    parser.add_argument("--time", type=int, default=10, help="Time in seconds.")
    parser.add_argument("--label", required=True, help="Label for the test.")
    args = parser.parse_args()

    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    folder = os.path.join("data", "raw")
    os.makedirs(folder, exist_ok=True)
    file_path = os.path.join(folder, f"{timestamp}_{args.label}.csv")

    saved = 0
    skipped = 0
    with serial.Serial(args.port, 115200, timeout=1) as port:
        port.reset_input_buffer()
        port.readline()  # First line might be cut off.

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"# label={args.label}\n")
            f.write(f"# date={timestamp}\n")
            f.write(f"# port={args.port}\n")
            f.write(f"# time={args.time}\n")
            f.write("t_ms,pin,n,raw_mean,mv_mean,mv_std\n")

            start = time.time()
            while time.time() - start < args.time:
                line = port.readline()
                text = line.decode(errors="ignore").strip()

                if is_data_line(text):
                    f.write(f"{text}\n")
                    saved += 1
                    print(f"Saved: {text}")
                else:
                    skipped += 1

    print(f"Measurements (saved: {saved}, skipped: {skipped}) in file: {file_path}")


if __name__ == "__main__":
    main()