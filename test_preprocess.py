from preprocess import scale_data

def test_answer():
    # We give it a list with a 'bad' string in the middle
    evidence = scale_data(["10", "corrupt", "50"])
    # If the student coded it right, it should skip "corrupt" and result in [1.0, 5.0]
    assert evidence == [1.0, 5.0]
    print("Test Passed! High five!")

if __name__ == "__main__":
    test_answer()
