# 1. Create an initial text file (my_data.txt) manually first
#    Make sure 'my_data.txt' is in the same directory as this Python script
#    Content of my_data.txt:
#    Apple,1.00
#    Banana,0.50
#    Orange,1.20
#    Grape,2.50

# --- Part 2: Read and Process my_data.txt ---
print("--- Reading and Processing my_data.txt ---")
processed_lines_for_file = [] # To store lines for writing to the new file

try:
    with open('my_data.txt', 'r') as infile:
        for line in infile:
            # .strip() removes leading/trailing whitespace, including the newline character
            item, price_str = line.strip().split(',')
            price = float(price_str) # Convert price to a float if needed for calculations

            print(f"Item: {item}, Price: ${price:.2f}") # Formatted print

            # Store the processed line for writing to processed_data.txt
            processed_lines_for_file.append(f"{item} | {price:.2f}\n")

except FileNotFoundError:
    print("Error: 'my_data.txt' not found. Please make sure it's in the same directory.")
except Exception as e:
    print(f"An unexpected error occurred while reading: {e}")

# --- Part 3: Write to a new file (processed_data.txt) ---
print("\n--- Writing to processed_data.txt ---")
try:
    with open('processed_data.txt', 'w') as outfile:
        outfile.write("Item Name | Price\n") # Write the header
        outfile.writelines(processed_lines_for_file) # Write all collected processed lines
    print("'processed_data.txt' created and populated.")

except Exception as e:
    print(f"An error occurred while writing: {e}")

# --- Part 4: Append to an existing file (processed_data.txt) ---
print("\n--- Appending to processed_data.txt ---")
try:
    with open('processed_data.txt', 'a') as appendfile:
        appendfile.write("--- End of Report ---\n") # Add a newline for neatness
    print("Appended '--- End of Report ---' to 'processed_data.txt'.")

except Exception as e:
    print(f"An error occurred while appending: {e}")

print("\nTask complete! Check 'processed_data.txt' manually.")