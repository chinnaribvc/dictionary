# Create an empty dictionary
dict={}
# Add a new key-value pair to the dictionary
dict={"name":"chinnari","age":23,"gender":"female"}
# Remove a key-value pair from the dictionary
dict.popitem()
print(dict)
# Update the value of an existing key
dict["name"]="siri"
print(dict)
# Retrieve the value associated with a given key
key="name"
print(dict[key])
# Write example use cases demonstrating the usage of each method in the DictionaryManager class
dict={"name":"chinnari","age":23,"gender":"female"}
print(dict.values())
print(dict.keys())
print(dict.pop("age"))
print(dict.clear())
print(dict.popitem())
