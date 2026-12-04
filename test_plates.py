from plates import is_valid


def test_length():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False
    assert is_valid("AB") == True
    assert is_valid("ABCDEF") == True


def test_start_with_two_letters():
    assert is_valid("12") == False
    assert is_valid("A2") == False
    assert is_valid("1A") == False
    assert is_valid("AA") == True


def test_numbers_placement():
    assert is_valid("CS50") == True
    assert is_valid("CS50P") == False
    assert is_valid("AAA22A") == False


def test_zero_placement():
    assert is_valid("CS05") == False
    assert is_valid("CS50") == True


def test_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("CS 50") == False
    assert is_valid("CS!50") == False
