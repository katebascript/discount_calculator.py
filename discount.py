def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage.

    Returns:
        float: The final price after the discount, or the original price if no discount is applied.
    """
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        # Return the price after applying the discount
        return price - discount_amount
    else:
        # Return the original price if the discount is less than 20%
        return price

# --- Main program execution ---

# Prompt the user to enter the original price
try:
    original_price_input = input("Enter the original price of the item: ")
    # Convert the input string to a floating-point number
    original_price = float(original_price_input)

    # Prompt the user to enter the discount percentage
    discount_percent_input = input("Enter the discount percentage: ")
    # Convert the input string to a floating-point number
    discount_percent = float(discount_percent_input)

    # Call the calculate_discount function to get the final price
    final_price = calculate_discount(original_price, discount_percent)

    # Check if a discount was applied
    if final_price < original_price:
        # Print the final price with a message indicating the discount was applied
        print(f"Final price after a {discount_percent:.2f}% discount: ${final_price:.2f}")
    else:
        # Print the original price with a message indicating no discount was applied
        print(f"No discount was applied. The original price is: ${original_price:.2f}")

except ValueError:
    # Handle the case where the user enters non-numeric input
    print("Invalid input. Please enter valid numbers for price and discount percentage.")
