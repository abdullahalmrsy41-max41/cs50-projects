from mainc import get_formated_name
def test_first_last_name():
    # Test that names like 'john doe' are formatted correctly.
    formatted_name = get_formated_name('john', 'doe')
    assert formatted_name == 'John Doe'

def test_first_last_middle_name():
    # Test that names like 'john doe smith' are formatted correctly.
    formatted_name = get_formated_name('john', 'doe', 'smith')
    assert formatted_name == 'John Smith Doe'