import numpy

def slice_me(family: list, start: int, end: int) -> list:
    try:
        if not isinstance(family, list):
                raise AssertionError("Input must be a list")
        if not isinstance(start, int) or not isinstance(end, int):
                raise AssertionError("start and end must be of type int")
        if not all(len(item) == len(family[0]) for item in family):
            raise AssertionError("Input list with different sizes.")
        print(f"My shape is : {numpy.array(family).shape}")
        print(f"My new shape is : {numpy.array(family)[start:end+1].shape}")
        return numpy.array(family)[start:end].tolist()
    except AssertionError as error:
        print(f"error: {error}")
        return ""
