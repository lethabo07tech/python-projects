import tkinter as tk
from tkinter import messagebox
import webbrowser

class IAWYSIAYourCreationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IAWYSIA your creation")
        self.root.geometry("400x600")

        # Create money frame
        self.create_money_frame = tk.Frame(self.root)
        self.create_money_frame.pack(fill="x")

        tk.Label(self.create_money_frame, text="Create Money").pack()
        self.create_money_entry = tk.Entry(self.create_money_frame, width=20)
        self.create_money_entry.pack()
        tk.Button(self.create_money_frame, text="Create", command=self.create_money).pack()

        # Send money frame
        self.send_money_frame = tk.Frame(self.root)
        self.send_money_frame.pack(fill="x")

        tk.Label(self.send_money_frame, text="Send Money").pack()
        tk.Label(self.send_money_frame, text="Account Holder/Name:").pack()
        self.account_holder_entry = tk.Entry(self.send_money_frame, width=20)
        self.account_holder_entry.pack()
        tk.Label(self.send_money_frame, text="Bank Name:").pack()
        self.bank_name_entry = tk.Entry(self.send_money_frame, width=20)
        self.bank_name_entry.pack()
        tk.Label(self.send_money_frame, text="Bank Account Number:").pack()
        self.bank_account_number_entry = tk.Entry(self.send_money_frame, width=20)
        self.bank_account_number_entry.pack()
        tk.Label(self.send_money_frame, text="Bank Account Type:").pack()
        self.bank_account_type_entry = tk.Entry(self.send_money_frame, width=20)
        self.bank_account_type_entry.pack()
        tk.Label(self.send_money_frame, text="CVV Number:").pack()
        self.cvv_number_entry = tk.Entry(self.send_money_frame, width=20)
        self.cvv_number_entry.pack()
        tk.Label(self.send_money_frame, text="Expire Date:").pack()
        self.expire_date_entry = tk.Entry(self.send_money_frame, width=20)
        self.expire_date_entry.pack()
        tk.Button(self.send_money_frame, text="Send", command=self.send_money).pack()

        # Wallet frame
        self.wallet_frame = tk.Frame(self.root)
        self.wallet_frame.pack(fill="x")

        tk.Label(self.wallet_frame, text="Wallet:").pack()
        self.wallet_label = tk.Label(self.wallet_frame, text="R0.00")
        self.wallet_label.pack()

    def create_money(self):
        try:
            amount = float(self.create_money_entry.get())
            if 1 <= amount <= 500000:
                self.wallet_label.config(text=f"R{amount:.2f}")
                messagebox.showinfo("Success", "Money created successfully!")
            else:
                messagebox.showerror("Error", "Invalid amount. Please enter a value between 1 and 500000.")
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter a valid amount.")

    def send_money(self):
        account_holder = self.account_holder_entry.get()
        bank_name = self.bank_name_entry.get()
        bank_account_number = self.bank_account_number_entry.get()
        bank_account_type = self.bank_account_type_entry.get()
        cvv_number = self.cvv_number_entry.get()
        expire_date = self.expire_date_entry.get()

        if not all([account_holder, bank_name, bank_account_number, bank_account_type, cvv_number, expire_date]):
            messagebox.showerror("Error", "Please fill in all the required fields.")
            return

        amount = self.wallet_label.cget("text").replace("R", "")
        item_name = "Transfer to " + account_holder

        self.payfast_payment(amount, item_name)

    def payfast_payment(self, amount, item_name):
        merchant_id = "23525111"
        merchant_key = "liq0ucbhpzqyn"
        return_url = "http://iawysiayourcreations.unaux.com"
        cancel_url = "http://iawysiayourcreations.unaux.com"
        notify_url = "http://iawysiayourcreations.unaux.com"

        url = (f"https://www.payfast.co.za/eng/process?merchant_id={merchant_id}"
               f"&merchant_key={merchant_key}&amount={amount}&item_name={item_name}"
               f"&return_url={return_url}&cancel_url={cancel_url}&notify_url={notify_url}")
        webbrowser.open(url)

root = tk.Tk()
app = IAWYSIAYourCreationApp(root)
root.mainloop()
