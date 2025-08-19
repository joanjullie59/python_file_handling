# File Read & Write + Error Handling Assignment
# By Joan Ouma

def main():
    # ask user for file name
    fname = input("Please enter the file name to read: ")

    try:
        # open the file and read its content
        with open(fname, "r") as f:
            data = f.read()

        # To modify the content a bit i.e. numbering each line
        lines = data.splitlines()
        new_lines = []
        for i, line in enumerate(lines, start=1):
            new_lines.append(f"{i}. {line}")

        # joins back the modified lines
        modified_data = "\n".join(new_lines)

        # write to a new file
        new_file = "modified_" + fname
        with open(new_file, "w") as f:
            f.write(modified_data)

        print("Done! Your modified file is saved as:", new_file)

    except FileNotFoundError:
        print("Oops!! That file doesn’t exist. Try again with the correct name.")
    except PermissionError:
        print("Permission denied!! You can’t read that file.")
    except Exception as e:
        print("Something went wrong:", e)


if __name__ == "__main__":
    main()
