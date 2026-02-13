import math
# File: lib/diary_entry.py

class DiaryEntry:
    # Public Properties:
    #   title: a string
    #   contents: a string

    def __init__(self, title, contents): # title, contents are strings
        self.title = title
        self.contents = contents
        self._stopped_at = 0

    def count_words(self):
        # Returns:
        #   An integer representing the number of words in the contents
        if not self.contents or not self.contents.strip():
            return 0
        list_of_words = self.contents.split(" ")
        return len(list_of_words)

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read per minute
        # Returns:
        #   An integer representing an estimate of the reading time in minutes for the contents at the given wpm.
        word_count = self.count_words()
        if word_count == 0:
            return 0
        
        return math.ceil(word_count/wpm)

    def reading_chunk(self, wpm, minutes):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read per minute
        #   minutes: an integer representing the number of minutes the user has to read
        # Returns:
        #   A string representing a chunk of the contents that the user could read in the given number of minutes. If called again, `reading_chunk` should return the next chunk, skipping what has already been read, until the contents is fully read. The next call after that it should restart from the beginning.
        if self.count_words() == 0:
            return "Couldn't find any words in the contents"
        elif (wpm * minutes > self.count_words()):
            return self.contents
        
        amount_to_read = wpm * minutes
        read_to_index = self._stopped_at + amount_to_read
        list_of_words = self.contents.split(" ")

        if read_to_index > self.count_words():
            chunk_to_return = list_of_words[self._stopped_at:]
            self._stopped_at = 0
            return " ".join(chunk_to_return)
        else:
            chunk_to_return = list_of_words[self._stopped_at: read_to_index]
            self._stopped_at = read_to_index
            return " ".join(chunk_to_return)
             

