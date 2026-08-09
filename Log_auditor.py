import sys
import json


def checking_arguments():
    if (len(sys.argv) != 3):
        exit("Specify Arguments Correctly.")
    return sys.argv[1], sys.argv[2]


def scan_log_file(input_file):
    line_number = 0
    flagged_line_number = 0
    flagged_logs = []

    try: 
        with open(input_file, "r") as log_file:
            for check_line in log_file:
                if not check_line.strip():
                    continue
                line_number += 1

                if any(word in check_line.upper() for word in ["ERROR", "WARNING", "CRITICAL"]):
                    flagged_line_number += 1
                    parts = check_line.split(" ", 3)
                    if len(parts) < 4:
                        continue
                    date, time, level, message = parts
                    flagged_dict={
                        "date" : date,
                        "time" : time,
                        "level" : level,
                        "message" : message.strip()
                    }
                    flagged_logs.append(flagged_dict)

        print ("Total Lines Checked: ", line_number)
        print ("Total Flagged Lines: ", flagged_line_number)

    except FileNotFoundError:
        print ("Specify the correct file names.")
    except PermissionError:
        print ("You do not have required permissions.")

    return flagged_logs


def output(output_file, flagged_logs):
    if not flagged_logs:
        print("No flagged logs to write or file read failed.")
        return
    with open(output_file, "w") as output_json:
        json.dump(flagged_logs, output_json, indent=4)
        print(f"[+] Successfully saved JSON report to: {output_file}")


def main():
    input_file, output_file = checking_arguments()
    flagged_data = scan_log_file(input_file)
    output(output_file, flagged_data)

if __name__ == "__main__":
    main()








