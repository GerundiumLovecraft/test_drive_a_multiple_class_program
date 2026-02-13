from lib.diary_entry import *
from lib.diary import *
from pytest import mark, fixture
import math

@mark.describe("Testing Diary class")
class TestDiaryInstance:

    @fixture
    def test_diary_entry_list(self):
        entry_one = DiaryEntry("Title one", "Very interesting contents. I would say, these contents are the most interesting among all the other contents")
        entry_two = DiaryEntry("Title two", "Not so interesting, but very deep thoughts are in these contents")
        entry_three = DiaryEntry("Title three", "blah blah blah")
        entry_four = DiaryEntry("Title four", "Here lies the secret knowledge about the mystical code. Here lies the secret knowledge about the mystical code. Here lies the secret knowledge about the mystical code. Here lies the secret knowledge about the mystical code. Actual wisdom. Here lies the secret knowledge about the mystical code. Here lies the secret knowledge about the mystical code. Here lies the secret knowledge about the mystical code.")
        entry_five = DiaryEntry("Title five", "Hello, diary! I love being silly and cute.")

        return [entry_one, entry_two, entry_three, entry_four, entry_five]
    
    @mark.it("Instantiates correctly, adds the diary entries to the list and returns them as a list")
    def test_public_fields(self, test_diary_entry_list):
        
        new_diary = Diary()

        for diary_entry in test_diary_entry_list:
            new_diary.add(diary_entry)
        
        result = new_diary.all()

        assert type(result) is list

        assert result == test_diary_entry_list
    
    @mark.it("@count_words() correctly counts the number of words in all the diary entries and returns the sum")
    def test_count_words(self, test_diary_entry_list):
        true_count = 0
        new_diary = Diary()

        for entry in test_diary_entry_list:
            true_count += entry.count_words()
            new_diary.add(entry)
        
        assert new_diary.count_words() == true_count
    
    @mark.it("@reading_time correctly returns the time in minutes it would take to read all the diary entries")
    def test_reading_time_for_all_entries(self, test_diary_entry_list):
        wpm = 5
        true_reading_time = 0
        new_diary = Diary()
        
        for entry in test_diary_entry_list:
            true_reading_time += entry.reading_time(wpm)
            new_diary.add(entry)
        
        assert new_diary.reading_time(wpm) == true_reading_time
    
    @mark.it("@find_best_entry_for_reading_time() correctly returns the most optimal diary entry to read in X min at Y wpm")
    def test_find_most_optimal_diary_entry(self, test_diary_entry_list):
        optimal_entry = test_diary_entry_list[0]
        wpm = 10
        minutes = 2
        words_to_be_read = wpm * minutes
        new_diary = Diary()

        for entry in test_diary_entry_list:
            new_diary.add(entry)
            product_to_word_count_ratio = words_to_be_read / entry.count_words()
            current_most_optimal_entry = words_to_be_read / optimal_entry.count_words()
            if product_to_word_count_ratio > current_most_optimal_entry and product_to_word_count_ratio <= 1.0:
                optimal_entry = entry


        result = new_diary.find_best_entry_for_reading_time(wpm, minutes)

        assert result == optimal_entry

            

