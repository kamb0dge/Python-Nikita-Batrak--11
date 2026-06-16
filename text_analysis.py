class TextStats:

    def __init__(self, text):
        self.text = text

    def count_words(self):
        return len(
            self.text.split()
        )

    def most_common_letter(self):

        letters = {}

        for char in self.text.lower():

            if char.isalpha():

                letters[char] = (
                    letters.get(char, 0)
                    + 1
                )

        return max(
            letters,
            key=letters.get
        )