import tkinter as tk

# =====================================================
# LOGIC FUNCTION
# Fokus hanya pada perhitungan diskon.
# =====================================================
def calculate_discount(price, discount):
    discount_amount = price * (discount / 100)
    return price - discount_amount


# =====================================================
# BUTTON HANDLER
# Dipanggil saat tombol ditekan atau Enter ditekan.
# =====================================================
def on_calculate(event=None):
    try:
        price = float(price_entry.get())
        discount = float(discount_entry.get())

        # --- Validasi ---
        if price <= 0:
            raise ValueError("Price must be greater than 0")

        if discount < 0 or discount > 100:
            raise ValueError("Discount must be between 0 and 100")

        final_price = calculate_discount(price, discount)

        # Format dengan thousand separator + 2 decimal
        formatted_price = f"Rp{final_price:,.2f}"

        result_label.config(
            text=f"Final Price: {formatted_price}",
            fg="green"
        )

    except ValueError as e:
        result_label.config(
            text=str(e),
            fg="red"
        )


# =====================================================
# MAIN WINDOW
# =====================================================
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("400x250")
root.resizable(False, False)


# =====================================================
# UI COMPONENTS
# =====================================================

title_label = tk.Label(root, text="Discount Calculator", font=("Arial", 16))
title_label.grid(row=0, column=0, columnspan=2, pady=15)

# --- Original Price ---
price_label = tk.Label(root, text="Original Price:")
price_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")

price_entry = tk.Entry(root)
price_entry.grid(row=1, column=1, padx=10, pady=5)

# --- Discount ---
discount_label = tk.Label(root, text="Discount (%):")
discount_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")

discount_entry = tk.Entry(root)
discount_entry.grid(row=2, column=1, padx=10, pady=5)

# --- Calculate Button ---
calculate_button = tk.Button(root, text="Calculate", command=on_calculate)
calculate_button.grid(row=3, column=0, columnspan=2, pady=15)

# --- Result ---
result_label = tk.Label(root, text="Final Price: Rp0.00", font=("Arial", 12))
result_label.grid(row=4, column=0, columnspan=2, pady=10)

# =====================================================
# UX Improvement
# =====================================================

price_entry.focus()  # Auto focus ke input pertama
root.bind("<Return>", on_calculate)  # Tekan Enter untuk calculate

# =====================================================
# RUN APPLICATION
# =====================================================
root.mainloop()
