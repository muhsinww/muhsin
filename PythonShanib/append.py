strin = "hello world "

# Remove spaces and count characters
count = len(strin.replace(" ", ""))

print("Number of characters excluding spaces:", count)

Number of characters excluding spaces: 10

try:
    # Open the file in read mode
    file = open("sample.txt", "r")

    # Read and print file content
    print(file.read())

    # Close the file
    file.close()

except FileNotFoundError:
    print("Error: The file does not exist.")