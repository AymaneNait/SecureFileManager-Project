def text_to_numbers(text):
    numbers = []

    for character in text:
        numbers.append(ord(character))

    return numbers


def numbers_to_text(numbers):
    text = ""

    for number in numbers:
        text += chr(number)

    return text