def give_bmi(
        height: list[int | float], weight: list[int | float]
        ) -> list[int | float]:
    try:
        if len(height) != len(weight):
            raise ValueError(
                "height and weight must have the same length")
        bmi_values_lst = []
        for h, w in zip(height, weight):
            if not isinstance(w, (int, float)) \
                    or not isinstance(h, (int, float)):
                raise TypeError(
                    "Height and weight must be integers or floats")
            if w <= 0 or h <= 0:
                raise ValueError("values must be positive.")
            bmi = w / (h ** 2)
            bmi_values_lst.append(bmi)
        return bmi_values_lst
    except Exception as error:
        print("An error occurred:", error)
        return []


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    try:
        if not isinstance(limit, float) and not isinstance(limit, int):
            raise TypeError("limit must be int or float")
        above_limit = []
        for value in bmi:
            if not isinstance(value, (int, float)):
                raise TypeError("BMI values must be integers or floats.")
            above_limit.append(value > limit)
        return above_limit
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
