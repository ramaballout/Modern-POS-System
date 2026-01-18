import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime


products = {
    "Sandwich Terces": {"price": 2.00, "stock": 10, "color": "#3357FF"},
    "Kinza Soda": {"price": 1.00, "stock": 15, "color": "#3357FF"},
    "Mineral Water": {"price": 0.50, "stock": 10, "color": "#3357FF"}
}

class ModernPOS:
    def __init__(self, root):
        self.root = root
        self.root.title("Premium POS System")
        self.root.geometry("800x600")
        self.root.configure(bg="#1e1e2e") 
        
        self.cart = {}
        self.total = 0.0

 
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.left_panel = tk.Frame(root, bg="#1e1e2e", padx=20, pady=20)
        self.left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        tk.Label(self.left_panel, text="CUSTOMER DETAILS", fg="#888ea8", bg="#1e1e2e", font=("Arial", 10, "bold")).pack(anchor="w")
        
        self.name_entry = self.create_input(self.left_panel, "Customer Name")
        self.age_entry = self.create_input(self.left_panel, "Customer Age")

        tk.Label(self.left_panel, text="AVAILABLE PRODUCTS", fg="#888ea8", bg="#1e1e2e", font=("Arial", 10, "bold"), pady=10).pack(anchor="w")
        
        grid_frame = tk.Frame(self.left_panel, bg="#1e1e2e")
        grid_frame.pack(fill=tk.BOTH, expand=True)

        for i, (name, info) in enumerate(products.items()):
            card = tk.Frame(grid_frame, bg="#2a2a3d", highlightbackground="#3b3b4f", highlightthickness=1, padx=10, pady=10)
            card.grid(row=i//2, column=i%2, padx=5, pady=5, sticky="nsew")
            
            tk.Label(card, text=name, fg="white", bg="#2a2a3d", font=("Arial", 11, "bold")).pack(anchor="w")
            tk.Label(card, text=f"{info['price']:.2f} JD", fg="#00d1ff", bg="#2a2a3d", font=("Arial", 10)).pack(anchor="w")
            
            btn = tk.Button(card, text="Add to Cart", bg=info['color'], fg="white", font=("Arial", 9, "bold"),
                            relief="flat", cursor="hand2", command=lambda n=name: self.add_to_cart(n))
            btn.pack(fill=tk.X, pady=5)

  
        self.right_panel = tk.Frame(root, bg="#252538", padx=20, pady=20, width=300)
        self.right_panel.pack(side=tk.RIGHT, fill=tk.Y)

        tk.Label(self.right_panel, text="YOUR CART", fg="white", bg="#252538", font=("Arial", 14, "bold")).pack(pady=10)
        
        self.cart_list = tk.Listbox(self.right_panel, bg="#1e1e2e", fg="white", borderwidth=0, font=("Arial", 10), height=15)
        self.cart_list.pack(fill=tk.BOTH, expand=True, pady=10)

        self.lbl_total = tk.Label(self.right_panel, text="Total: 0.00 JD", fg="#00ff88", bg="#252538", font=("Arial", 12, "bold"))
        self.lbl_total.pack(pady=5)

        self.btn_checkout = tk.Button(self.right_panel, text="COMPLETE PURCHASE", bg="#00d1ff", fg="white", 
                                      font=("Arial", 10, "bold"), pady=10, relief="flat", command=self.checkout)
        self.btn_checkout.pack(fill=tk.X, pady=10)

    def create_input(self, parent, placeholder):
        frame = tk.Frame(parent, bg="#1e1e2e", pady=5)
        frame.pack(fill=tk.X)
        entry = tk.Entry(frame, bg="#2a2a3d", fg="white", insertbackground="white", borderwidth=0, font=("Arial", 11))
        entry.pack(fill=tk.X, ipady=8)
        entry.insert(0, placeholder)
        entry.bind("<FocusIn>", lambda e: entry.delete(0, tk.END) if entry.get() == placeholder else None)
        return entry

    def add_to_cart(self, name):
        if products[name]["stock"] > 0:
            products[name]["stock"] -= 1
            self.cart[name] = self.cart.get(name, 0) + 1
            self.total += products[name]["price"]
            self.update_ui()
        else:
            messagebox.showwarning("Out of Stock", f"Sorry, {name} is sold out!")

    def update_ui(self):
        self.cart_list.delete(0, tk.END)
        for item, qty in self.cart.items():
            self.cart_list.insert(tk.END, f" {qty}x  {item}")
        self.lbl_total.config(text=f"Total: {self.total:.2f} JD")

    def checkout(self):
        name = self.name_entry.get()
        age_raw = self.age_entry.get()
        
        if name == "Customer Name" or not age_raw.isdigit():
            messagebox.showerror("Error", "Please enter valid name and age!")
            return

        age = int(age_raw)
        discount = 0.15 if age < 16 or age > 50 else 0.0
        disc_amt = self.total * discount
        final = self.total - disc_amt

        receipt = f"--- OFFICIAL RECEIPT ---\n"
        receipt += f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        receipt += f"Customer: {name}\n\n"
        for item, qty in self.cart.items():
            receipt += f"{item} (x{qty}): {qty*products[item]['price']:.2f} JD\n"
        receipt += "-"*25 + "\n"
        receipt += f"Subtotal: {self.total:.2f} JD\n"
        receipt += f"Discount: -{disc_amt:.2f} JD\n"
        receipt += f"TOTAL: {final:.2f} JD"

        messagebox.showinfo("Success", receipt)
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernPOS(root)
    root.mainloop()