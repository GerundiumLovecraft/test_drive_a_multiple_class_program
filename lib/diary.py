import math
from lib.diary_entry import *

# File: lib/diary.py

class Diary:
    def __init__(self):
        self._entry_list = list()
        pass

    def add(self, entry):
        # Parameters:
        #   entry: an instance of DiaryEntry
        # Returns:
        #   Nothing
        # Side-effects:
        #   Adds the entry to the entries list
        self._entry_list.append(entry)

    def all(self):
        # Returns:
        #   A list of instances of DiaryEntry
        return self._entry_list

    def count_words(self):
        # Returns:
        #   An integer representing the number of words in all diary entries
        # HINT:
        #   This method should make use of the `count_words` method on DiaryEntry.
        list_of_entries = self.all()
        count = sum([entry.count_words() for entry in list_of_entries])

        return count

    def reading_time(self, wpm):
        # Parameters:
        #   wpm: an integer representing the number of words the user can read
        #        per minute
        # Returns:
        #   An integer representing an estimate of the reading time in minutes
        #   if the user were to read all entries in the diary.
        
        return sum([entry.reading_time(wpm) for entry in self.all()])

    def find_best_entry_for_reading_time(self, wpm, minutes):
        # Parameters:
        #   wpm:     an integer representing the number of words the user can
        #            read per minute
        #   minutes: an integer representing the number of minutes the user has
        #            to read
        # Returns:
        #   An instance of DiaryEntry representing the entry that is closest to,
        #   but not over, the length that the user could read in the minutes
        #   they have available given their reading speed.
        list_of_entries = self.all()
        words_to_be_read = wpm * minutes
        entry_to_return = list_of_entries[0]

        for entry in list_of_entries:
            product_to_word_count_ratio = words_to_be_read / entry.count_words()
            current_most_optimal_entry = words_to_be_read / entry_to_return.count_words()
            if product_to_word_count_ratio > current_most_optimal_entry and product_to_word_count_ratio <= 1.0:
                entry_to_return = entry
        
        return entry_to_return



