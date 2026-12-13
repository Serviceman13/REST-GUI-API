import tkinter as tk
from tkinter import ttk, messagebox
import json
import urllib.request
import re

API_URL = "http://localhost:5000/submit"

root = tk.Tk()
root.title("Purchase Form App")

# ---------- FORM VARIABLES ----------

product_id_var = tk.StringVar()
description_var = tk.StringVar()
name_var = tk.StringVar()
email_var = tk.StringVar()
price_var = tk.StringVar()
online_purchase = tk.BooleanVar()

# ---------- LAYOUT ----------

frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E))

# Product ID
ttk.Label(frame, text="Product ID:").grid(column=0, row=0, sticky=tk.W)
product_id_entry = ttk.Entry(frame, width=30, textvariable=product_id_var)
product_id_entry.grid(column=1, row=0)

# Description
ttk.Label(frame, text="Description:").grid(column=0, row=1, sticky=tk.W)
description_entry = ttk.Entry(frame, width=30, textvariable=description_var)
description_entry.grid(column=1, row=1)

# Customer Name
ttk.Label(frame, text="Customer Name:").grid(column=0, row=2, sticky=tk.W)
name_entry = ttk.Entry(frame, width=30, textvariable=name_var)
name_entry.grid(column=1, row=2)

# Customer Email
ttk.Label(frame, text="Customer Email:").grid(column=0, row=3, sticky=tk.W)
email_entry = ttk.Entry(frame, width=30, textvariable=email_var)
email_entry.grid(column=1, row=3)

# Purchase Price
ttk.Label(frame, text="Price ($):").grid(column=0, row=4, sticky=tk.W)
price_entry = ttk.Entry(frame, width=30, textvariable=price_var)
price_entry.grid(column=1, row=4)

# Online Purchase
ttk.Checkbutton(frame, text="Online Purchase", variable=online_purchase).grid(
    column=1, row=5, sticky=tk.W
)

# Submit button
submit_btn = ttk.Button(frame, text="Submit", command=lambda: submit_form())
submit_btn.grid(row=6, columnspan=2, pady=(10, 0))

# ---------- VALIDATION ----------


def validate() -> bool:
    if not product_id_var.get().strip():
        messagebox.showerror("Validation Error", "Product ID cannot be empty.")
        return False

    if not description_var.get().strip():
        messagebox.showerror("Validation Error", "Description cannot be empty.")
        return False

    if not name_var.get().strip():
        messagebox.showerror("Validation Error", "Name cannot be empty.")
        return False

    email = email_var.get().strip()

    if not re.fullmatch(
        r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+",
        email,
    ):
        messagebox.showerror("Validation Error", "Enter a valid email address.")
        return False

    try:
        price = float(price_var.get())
    except ValueError:
        messagebox.showerror("Validation Error", "Enter a numeric price.")
        return False

    if not 0 <= price <= 1000:
        messagebox.showerror("Validation Error", "Price must be between $0 and $1000.")
        return False

    return True

    # ---------- COLLECT DATA ----------


def collect_data() -> dict:
    return {
        "product_id": product_id_var.get().strip(),
        "description": description_var.get().strip(),
        "name": name_var.get().strip(),
        "email": email_var.get().strip(),
        "price": float(price_var.get()),
        "online_purchase": online_purchase.get(),
    }


# ---------- SUBMIT FORM ----------


def submit_form() -> None:
    if not validate():
        return

    payload = collect_data()
    json_payload = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        API_URL,
        data=json_payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req) as resp:
            result = json.loads(resp.read().decode())
            messagebox.showinfo("Success", f"Server replied: {result}")

    except urllib.error.HTTPError as e:
        error_msg = e.read().decode()
        messagebox.showerror("API Error", f"{e.code} - {error_msg}")

    except Exception as exc:
        messagebox.showerror("Connection Error", str(exc))


if __name__ == "__main__":
    root.mainloop()
