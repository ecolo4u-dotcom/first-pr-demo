from wordcount import word_count


def test_counts_basic_words():
    assert word_count("the cat sat on the mat") == {
        "the": 2,
        "cat": 1,
        "sat": 1,
        "on": 1,
        "mat": 1,
    }


def test_is_case_insensitive():
    assert word_count("Cat cat CAT") == {"cat": 3}


def test_strips_punctuation():
    assert word_count("Hello, world!") == {"hello": 1, "world": 1}


def test_empty_string():
    assert word_count("") == {}


def test_punctuation_only_string():
    assert word_count("... !? ,,,") == {}
