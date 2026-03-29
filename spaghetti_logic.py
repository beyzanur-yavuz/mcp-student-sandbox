from typing import List

TAX_MULTIPLIER = 1.15

def calculate_totals_with_tax(prices: List[float]) -> List[float]:
    """
    Calculates the final prices after applying the tax multiplier.
    """
    return [price * TAX_MULTIPLIER for price in prices]

def log_totals(totals: List[float], log_file: str = "log.txt") -> None:
    """
    Appends the calculated totals to the specified log file.
    """
    with open(log_file, "a") as file:
        file.write(f"{totals}\n")

def print_totals(totals: List[float]) -> None:
    """
    Prints the totals to the console.
    """
    for total in totals:
        print(f"Total: {total:.2f}")

def process_data(prices: List[float]) -> List[float]:
    """
    Orchestrates the calculation of totals, printing, and logging.
    """
    totals = calculate_totals_with_tax(prices)
    print_totals(totals)
    log_totals(totals)
    return totals
