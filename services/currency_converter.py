from configparser import Error


def convet_to_local(value, currency) -> float | None:
    match currency:
        case "Pound":
            return value
        case "LKR":
            pass
        case _:
            raise Error("Invalide currency type")
