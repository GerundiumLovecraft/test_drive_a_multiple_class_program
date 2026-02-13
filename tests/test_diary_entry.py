from lib.diary_entry import *
from pytest import mark
import math

@mark.describe("Testing DiaryEntry class")
class TestDiaryEntryInstance:
    
    @mark.it("Instantiates correctly and assigns the parameters")
    def test_public_fields(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        new_diary_entry = DiaryEntry(title, contents)

        assert new_diary_entry.title == title
        
        assert new_diary_entry.contents == contents
    
    @mark.it("count_Words() returns a word count of contents if string is not empty")
    def test_count_words_contents_not_empty(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        new_diary_entry = DiaryEntry(title, contents)
        word_count = len(contents.split(" "))

        result = new_diary_entry.count_words()

        assert result == word_count

    @mark.it("count_words() returns word count of 0 if the string is empty")
    def test_count_words_contents_empty(self):
        title = "Cool Title"
        contents = ""
        new_diary_entry = DiaryEntry(title, contents)

        assert new_diary_entry.count_words() == 0
    
    @mark.it("count_words() returns 0 if the contents consist only of whitespaces")
    def test_count_words_contents_whitespaces_only(self):
        title = "Cool Title"
        contents = "       "
        new_diary_entry = DiaryEntry(title, contents)

        assert new_diary_entry.count_words() == 0

    @mark.it("reading_time() returns reading time in minutes if the contents are present")
    def test_reading_time_contents_not_empty(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        wpm = 4
        new_diary_entry = DiaryEntry(title, contents)

        word_count = new_diary_entry.count_words()
        reading_time = math.ceil(word_count/wpm)

        assert new_diary_entry.reading_time(wpm) == reading_time

    @mark.it("reading_time() returns 0 if contents are empty")
    def test_reading_time_contents_empty(self):
        title = "Cool Title"
        contents = ""
        wpm = 4
        new_diary_entry = DiaryEntry(title, contents)

        assert new_diary_entry.reading_time(wpm) == 0

    @mark.it("reading_time() returns 0 if contents consist only of whitespaces")
    def test_reading_time_contents_contain_whitespaces_only(self):
        title = "Cool Title"
        contents = "       "
        wpm = 4
        new_diary_entry = DiaryEntry(title, contents)

        assert new_diary_entry.reading_time(wpm) == 0

    @mark.it("reading_chunk() returns the chunk with given parameters when started from the beginning")
    def test_reading_chunk_content_present_start_from_zero(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        wpm = 4
        minutes = 2
        new_diary_entry = DiaryEntry(title, contents)
        contents_to_be_returned = " ".join(contents.split(" ")[:wpm*minutes])

        assert new_diary_entry.reading_chunk(wpm, minutes) == contents_to_be_returned
    
    @mark.it("reading_chunk() returns all of the contents, when the product of wpm and minutes exceeds the length of the contents")
    def test_reading_chunk_content_present_wpm_minutes_exceed_length(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        wpm = 4
        minutes = 6
        new_diary_entry = DiaryEntry(title, contents)

        assert new_diary_entry.reading_chunk(wpm, minutes) == contents
    
    @mark.it("reading_chunk() keeps a track of place, where the user stopped last time")
    def test_reading_chunk_keeps_a_track_of_last_stop(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        wpm = 4
        minutes = 1
        start_index = 0
        end_index = wpm * minutes
        
        new_diary_entry = DiaryEntry(title, contents)

        number_of_iter = math.ceil(new_diary_entry.reading_time(wpm) / minutes)

        for _ in range(number_of_iter):
            contents_to_be_returned = " ".join(contents.split(" ")[start_index:end_index])

            assert new_diary_entry.reading_chunk(wpm, minutes) == contents_to_be_returned

            start_index = end_index
            end_index += wpm * minutes
    
    @mark.it("reading_chunk() starts from the beginning when contents are fully read")
    def test_reading_chunk_starts_from_beginning_after_completing_contents(self):
        title = "Cool Title"
        contents = "Today is a great day. I am looking forward to meeting my friends this evening."
        wpm = 4
        minutes = 3
        
        new_diary_entry = DiaryEntry(title, contents)

        new_diary_entry.reading_chunk(wpm, minutes)
        new_diary_entry.reading_chunk(wpm, minutes)

        contents_to_be_returned = " ".join(contents.split(" ")[:wpm*minutes])

        assert new_diary_entry.reading_chunk(wpm, minutes) == contents_to_be_returned

    @mark.it("reading_chunk() returns message 'Couldn\'t find any words in the contents' if the string is empty or contains whitespaces only")
    def test_reading_chunk_returns_message_when_no_contents(self):
        title = "Cool Title"
        contents_one = ""
        contents_two = "          "
        message = "Couldn't find any words in the contents"
        wpm = 4
        minutes = 3
        
        new_diary_entry_one = DiaryEntry(title, contents_one)
        new_diary_entry_two = DiaryEntry(title, contents_two)

        assert new_diary_entry_one.reading_chunk(wpm, minutes) == message

        assert new_diary_entry_two.reading_chunk(wpm, minutes) == message