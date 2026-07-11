def calculate_probability(pulls, base_rate=0.006):
    """
    Calcula la probabilidad de obtener al menos un personaje de 5 estrellas
    en un número dado de tiradas (pulls), usando una tasa base (ej. 0.6%).
    """
    if pulls < 0:
        raise ValueError("El número de tiradas no puede ser negativo")
    
    probability_of_none = (1 - base_rate) ** pulls
    probability_of_at_least_one = 1 - probability_of_none
    
    return round(probability_of_at_least_one * 100, 2)
