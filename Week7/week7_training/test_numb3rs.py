from numb3rs import validate

def test_valid():
    assert validate("1.2.3.4") == True
    assert validate("255.255.255.255") == True


def test_out_of_range():
    assert validate("256.999.256.1") == False
    assert validate("1.1.1.9999") == False

def test_weird():
    assert validate("cat") == False
