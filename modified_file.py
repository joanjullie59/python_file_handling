1. # File Read & Write + Error Handling Assignment
2. # By Joan Ouma
3. 
4. def main():
5.     # ask user for file name
6.     fname = input("Please enter the file name to read: ")
7. 
8.     try:
9.         # open the file and read its content
10.         with open(fname, "r") as f:
11.             data = f.read()
12. 
13.         # To modify the content a bit i.e. numbering each line
14.         lines = data.splitlines()
15.         new_lines = []
16.         for i, line in enumerate(lines, start=1):
17.             new_lines.append(f"{i}. {line}")
18. 
19.         # joins back the modified lines
20.         modified_data = "\n".join(new_lines)
21. 
22.         # write to a new file
23.         new_file = "modified_" + fname
24.         with open(new_file, "w") as f:
25.             f.write(modified_data)
26. 
27.         print("Done! Your modified file is saved as:", new_file)
28. 
29.     except FileNotFoundError:
30.         print("Oops!! That file doesn’t exist. Try again with the correct name.")
31.     except PermissionError:
32.         print("Permission denied!! You can’t read that file.")
33.     except Exception as e:
34.         print("Something went wrong:", e)
35. 
36. 
37. if __name__ == "__main__":
38.     main()