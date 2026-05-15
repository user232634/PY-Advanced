def checker(text):
    if type(text):
        if type(text) != str:
            raise TypeError(
                f'{type(text)} is not a string')
    else:
        return text

checker(123)