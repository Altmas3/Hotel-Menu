import tkinter as tk
from tkinter import messagebox, Toplevel
from PIL import Image, ImageTk  # pip install pillow

# --- Cafe Menu Data ---
MENU = {
    "Coffee": 60,
    "Tea": 40,
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "Sandwich": 90,
    "Cold Drink": 50,
    "Ice Cream": 70
}

class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("☕ Cafe Restaurant Ordering System")
        self.root.geometry("700x750")
        self.root.config(bg="#fff8e7")

        tk.Label(root, text="🍴 Welcome to Cafe GUJRAT 🍴",
                 font=("Arial Rounded MT Bold", 22, "bold"),
                 bg="#fff8e7", fg="#bc6c25").pack(pady=15)

        self.vars = {}
        self.qty_entries = {}

        # --- Menu Section ---
        menu_frame = tk.Frame(root, bg="#fff8e7")
        menu_frame.pack(pady=10)

        tk.Label(menu_frame, text="Select Items:",
                 font=("Arial", 18, "bold"),
                 bg="#fff8e7", fg="#283618").grid(row=0, column=0, columnspan=3, pady=10)

        for i, (item, price) in enumerate(MENU.items(), start=1):
            var = tk.IntVar()
            self.vars[item] = var
            tk.Checkbutton(menu_frame, text=f"{item} - ₹{price}",
                           variable=var, font=("Arial", 14),
                           bg="#fff8e7").grid(row=i, column=0, sticky="w", padx=20, pady=6)

            qty = tk.Entry(menu_frame, width=5, font=("Arial", 14))
            qty.grid(row=i, column=1, padx=10)
            qty.insert(0, "0")
            self.qty_entries[item] = qty

        # --- Generate Bill Button ---
        tk.Button(root, text="🧾 Generate Bill", font=("Arial", 16, "bold"),
                  bg="#dda15e", fg="white", width=15,
                  command=self.generate_bill).pack(pady=30)

        # --- Exit Button ---
        tk.Button(root, text="Exit", font=("Arial", 13, "bold"),
                  bg="#bc6c25", fg="white", command=root.quit).pack(pady=10)

    def generate_bill(self):
        total = 0
        bill_items = []

        for item, price in MENU.items():
            if self.vars[item].get() == 1:
                try:
                    qty = int(self.qty_entries[item].get())
                except ValueError:
                    qty = 0
                if qty > 0:
                    item_total = price * qty
                    total += item_total
                    bill_items.append(f"{item:15} x{qty:<2} = ₹{item_total}")
                else:
                    bill_items.append(f"{item:15} - ❌ Invalid Qty")

        if not bill_items:
            messagebox.showwarning("No Selection", "Please select at least one item!")
            return

        tax = total * 0.05
        grand_total = total + tax

        self.show_bill_window(bill_items, total, tax, grand_total)

    def show_bill_window(self, items, total, tax, grand_total):
        bill_win = Toplevel(self.root)
        bill_win.title("🧾 Your Cafe GUJRAT Bill")
        bill_win.geometry("850x600")
        bill_win.config(bg="#fefae0")

        tk.Label(bill_win, text="Cafe GUJRAT Billing Receipt",
                 font=("Arial Rounded MT Bold", 20, "bold"),
                 bg="#fefae0", fg="#bc6c25").pack(pady=15)

        frame = tk.Frame(bill_win, bg="#fefae0")
        frame.pack(pady=5)

        # --- Bill Text Area (Left) ---
        bill_text = tk.Text(frame, width=45, height=18, font=("Courier New", 14), bg="white", relief="sunken")
        bill_text.grid(row=0, column=0, padx=10)

        bill_text.insert(tk.END, "🧾 Cafe GUJRAT Bill 🧾\n\n")
        for line in items:
            bill_text.insert(tk.END, f"{line}\n")
        bill_text.insert(tk.END, f"\n{'-'*40}\n")
        bill_text.insert(tk.END, f"Subtotal: ₹{total:.2f}\n")
        bill_text.insert(tk.END, f"GST (5%): ₹{tax:.2f}\n")
        bill_text.insert(tk.END, f"Total: ₹{grand_total:.2f}\n")
        bill_text.insert(tk.END, f"\n{'-'*40}\nThank you! Visit Again 💖")

        bill_text.config(state="disabled")

        # --- Payment Section (Right) ---
        pay_frame = tk.Frame(frame, bg="#fefae0")
        pay_frame.grid(row=0, column=1, padx=20, sticky="n")

        tk.Label(pay_frame, text="💳 Pay via UPI",
                 font=("Arial", 16, "bold"), bg="#fefae0", fg="#283618").pack(pady=10)

        # --- QR Scanner Placeholder ---
        try:
            qr_img = Image.open("qr_photo.jpeg")  # your QR image file name
        except FileNotFoundError:
            # create blank placeholder if no image
            qr_img = Image.new("RGB", (180, 180), color="lightgray")
        qr_img = qr_img.resize((180, 180))
        qr_photo = ImageTk.PhotoImage(qr_img)

        qr_label = tk.Label(pay_frame, image=qr_photo, bg="#fefae0")
        qr_label.image = qr_photo
        qr_label.pack(pady=10)

        tk.Label(pay_frame, text="(Scan to Pay)", font=("Arial", 12), bg="#fefae0").pack(pady=5)
        tk.Label(pay_frame, text="Your UPI: akbelim999@okhdfcbank",
                 font=("Arial", 12, "italic"), bg="#fefae0", fg="#606c38").pack(pady=5)


# --- Run App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
