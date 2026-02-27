def longest_word_starting_with_c(filename):
    # Open the file in read mode
    file = open(filename, "r")

    longest_word = ""  # This will store the longest word found

    # Go through each line in the file
    for line in file:

        # Split the line into words
        words = line.split()

        # Check each word
        for word in words:

            # Remove common punctuation (basic cleaning)
            word = word.strip(".,!?;:\"()")

            # Check if word starts with "c"
            if word.startswith("c"):

                # If this word is longer than current longest, replace it
                if len(word) > len(longest_word):
                    longest_word = word

    file.close()  # Always close the file

    return longest_word

print(longest_word_starting_with_c("url_check.py"))

Returns: "character"