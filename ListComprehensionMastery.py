
words = ["apple", "bat", "cherry", "dog", "elderberry"]

# new list for converting words to uppercase that has =>4 chars
output = [word.upper() for word in words if len(word) >= 4]

# display the original words array
print("Original words array:")
print(words)

# display the output array
print("\nFiltered and uppercase output array:")
print(output)