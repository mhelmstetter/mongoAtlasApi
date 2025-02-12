import json

# Input and output file names
input_file = "export.json"
output_file = "filtered_exports.json"

# Read the JSON data from the file
with open(input_file, "r", encoding="utf-8") as file:
    data = json.load(file)

# Remove SLACK type notifications
for result in data.get("results", []):
    result["notifications"] = [n for n in result.get("notifications", []) if n.get("typeName") != "SLACK"]

# Write the modified JSON to a new file
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print(f"Filtered JSON written to {output_file}")

