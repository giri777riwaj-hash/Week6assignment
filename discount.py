TAX_RATE = 0.13  # global constant — 13% VAT

def apply_discount(price, percent):
    discount_amount = price * (percent / 100)
    return price - discount_amount

def apply_tax(price):
    return price * (1 + TAX_RATE)

def final_price(price, discount_pct):
    discounted = apply_discount(price, discount_pct)
    return apply_tax(discounted)