from datetime import datetime
import base64
import os
import tkinter as tk
from tkinter import font, messagebox, ttk
import webbrowser

# Embedded dummy signature and QR code images (base64-encoded PNG).
# These are used automatically for the "Authorized Biller Sign" on bills
# and the "Scan to Pay" QR code in the payment popup / printed invoice,
# so the app works out-of-the-box without needing separate image files
# next to the script. Drop your own "dummy_sig.png" / "dummy_qr.png"
# file next to dairy.py to override these with your real signature/QR.
DUMMY_SIGNATURE_B64 = (
    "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"
    "KNNdCHk2q7M7dc1LeBXmuhNYosbVypZLQ0+/HRs2vrgIuf/DHeTRZWm7pnLl5O8Dp356JaWbcY+o/YaKLC0Vug0hgaEb6c6TGNI/"
    "RakdvxETq+xXwTtWPs+asG43k5INbjqc8wTJsi5u/Z0aTxP/7HX9De/tJ+7fyBlOWeSPm985knFwUHlbUugQPf2p4bdaa+DY5z9S"
    "vsYrKhvvpl2UQS94md2WzJpJlc2626x9igZH2vhz+8If1774V2/c2W+tnNM9a04PX93MhhXHv6dSKfduWx9JHQyM02fsBW5c3TCj"
    "VjADt5o6D6LyfRP3xr9ppfbF3RKNw817VXRuSZyGtzXgqe2ZUam6W63UZ97vEHHMUfxxdXpxjfteWXVIuFLJcSI5Ot479qKkSGLB"
    "d3DIfHFbnu6iO7r1+69cjYiNjKkJWdxu1ufFnFedco1fuT66f89Ttqsyvf+XwvMlS5PrfnxN90vj0m2r6t6f3dLmTaXK7OZ9i+Jd"
    "fHJIRCtWMrfPt7J6L+4lTS24eY/cvmwYRGjCP0wVzEJ0dM9jIpJfDQRnEYzEPZ4ZgesyN34prvEREpfZwQaXc6vN5dNLpXgbOZZF"
    "DJNV6lTNtApLlXX7SbiC3pnnsLNGj0b4jBJZd9Oq5yebB2TOKxhET4RXhFBJsU8POv9lxyt85x3cvQhGVnVe3TZxvBJL3/qO7vxW"
    "Cb53aajU3XIg11Xzm4rPZFChn+73z+sV+ILEKpfMDvOgfNU25yctREKf5DIxwZHFxVmL3Ytq4gLXIedS5G0idhAFrSIWr1L7Q7UE"
    "hbdexMJp1v65ELj78kgfmsPd5p1lnLsO3n5Bp9d4SYqml1RbHmbW7CC6UWO7LCaNMio9HOCKmHqY1b2rbv0PX3DGbV1MXZHJRT1D"
    "92gfOi7KGZnzM+p1ZLwwRxZ1DBWQRaBU+T2eU5H6oP+ac0VQ0vveGVbzi608qt5bBacryF5X54w7235R2a82VFopmS+JLb4zy6zw"
    "k5PXxSYx0CZYl50OuoXWxVfJT3voVMQRtfyf3pMvnfdL4OxabRz4s3XxrVXFazd+sVkEdltwy8lV18a7+VdrN2rm+ZiaUs/xlsyK"
    "3RCGpyhKTJ1S/BNrMhzipY+0LX6mljo/7WCxqPKZBsEXlUUdH/ZkiGEYL2PScBuAJbUC3C2p+BXBulKei/vl4xKyCqTHzjWDeZuy"
    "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"
)

DUMMY_QR_B64 = (
    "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"
    "MIm/BjaCfWOAUbLbvIY8tKtWz7Nd456X4suD/qDWlR8C9wrJ8vkH6occhGv1eJ6lWR0ilGk3tPk9PHweoHfONWbaGZGEuZrANvx3"
    "yoLs1BvyZkuagyPYYqQZX5KUnyJP+QKl9UHNecv96rX5MrZOanVQVi9oGoHj652rv+ISeXnKrPpcXpNvrVZDLY/PM3nR5pHq/aPq"
    "YmmU1e+bi+XsRdQ8dJ6pf5lYWuVsZg/nl7b7ffSv9yJpAFaOPcx/VkmwAZTfvUPP16xXf2xRRCvPqYjnn0l8Hh7fw+pNVH6p7ieo"
    "SPTUGJ6E1PJOCExFItBTVD2LcU7UZdHqx3jTO8N31fbOcG81z1kqtgcO+kk9HmL7PRnJavIzd3EdbnvncSEUqussLe8UNkQDhvFz"
    "fetKfLORan+PM5CFevDzpIIfTho7V5PCTBf/D298Z8Cxv5Of2h423Y3XA/n4tYsUT1xvKrZjtM/pjXvadva7o7Z7RE3NzDjBB9Zb"
    "TfLie8S21/oc75JEec6WZG1LG9fhv5efEqZLnilJ4tN+3HbX8S2OledsSda2tHEdPml+ZsbZyi+N44/xh79fvklesBZQfr3S8lee"
    "NsunV1Vp8K58n/sqbU7Aj0950ABjR/Ehr9rnTQ1fnoClGjig3j2n1/I3i0XAjr9WC9HWh9V78DCw7nuvr5UrlyzFTt20JNAWRdlo"
    "PL1Po9tqtX9/Y97rQb5aLJ6+3qfkubCqlk0L8lSZWmMTCwoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoK"
    "CgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCgoKCvrP6v8EjznjJdaoOAAA"
    "AABJRU5ErkJggg=="
)

class SharmaDairyApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Sharma Dairy Management & Billing System")
    self.root.geometry("980x780")
    self.root.configure(bg="#f4f6f4")

    # Modern font defaults
    self.main_font = font.Font(family="Segoe UI", size=11)
    self.header_font = font.Font(family="Segoe UI", size=18, weight="bold")
    self.card_title_font = font.Font(family="Segoe UI", size=13, weight="bold")

    # Image references to prevent Tkinter garbage collection
    self.sig_photo = None
    self.qr_photo = None

    # Bill Items Storage
    self.bill_items = []

    self._build_ui()

  def _get_image_path(self, filenames):
    """Helper method to locate image files in the local script directory."""
    for name in filenames:
      if os.path.exists(name):
        return name
    return None

  def _get_sig_photo_image(self):
    """Returns a tk.PhotoImage for the Authorized Signature.

    Uses an external "dummy_sig.png" (or "dummy sig.png"/.jpg) next to the
    script if present, otherwise falls back to the embedded dummy signature.
    """
    sig_file = self._get_image_path(
        ["dummy sig.png", "dummy_sig.png", "dummy sig.jpg"]
    )
    if sig_file:
      return tk.PhotoImage(file=sig_file)
    return tk.PhotoImage(data=DUMMY_SIGNATURE_B64)

  def _get_qr_photo_image(self):
    """Returns a tk.PhotoImage for the Payment QR Code.

    Uses an external "dummy_qr.png" (or "dummy qr.png"/.jpg) next to the
    script if present, otherwise falls back to the embedded dummy QR code.
    """
    qr_file = self._get_image_path(
        ["dummy qr.png", "dummy_qr.png", "dummy qr.jpg"]
    )
    if qr_file:
      return tk.PhotoImage(file=qr_file)
    return tk.PhotoImage(data=DUMMY_QR_B64)

  def _get_sig_img_src(self):
    """Returns an <img> src usable in the printed HTML invoice.

    Prefers an external "dummy_sig.png" file path (so the browser can load
    it directly); otherwise falls back to an embedded base64 data URI so the
    signature always appears even without a separate image file.
    """
    sig_file = self._get_image_path(
        ["dummy sig.png", "dummy_sig.png", "dummy sig.jpg"]
    )
    if sig_file:
      return sig_file
    return f"data:image/png;base64,{DUMMY_SIGNATURE_B64}"

  def _get_qr_img_src(self):
    """Returns an <img> src usable in the printed HTML invoice.

    Prefers an external "dummy_qr.png" file path (so the browser can load
    it directly); otherwise falls back to an embedded base64 data URI so the
    payment QR code always appears even without a separate image file.
    """
    qr_file = self._get_image_path(
        ["dummy qr.png", "dummy_qr.png", "dummy qr.jpg"]
    )
    if qr_file:
      return qr_file
    return f"data:image/png;base64,{DUMMY_QR_B64}"

  def _build_ui(self):
    # 1. HEADER SECTION
    header = tk.Frame(self.root, bg="#2e7d32")
    header.pack(fill="x", side="top")

    header_title = tk.Label(
        header,
        text="🥛 SHARMA DAIRY & FOODS",
        font=self.header_font,
        fg="#ffffff",
        bg="#2e7d32",
    )
    header_title.pack(pady=(15, 2))

    header_sub = tk.Label(
        header,
        text="Daily Sales, Online Billing & Print Portal",
        font=("Segoe UI", 10, "italic"),
        fg="#e8f5e9",
        bg="#2e7d32",
    )
    header_sub.pack(pady=(0, 15))

    # Main Container Frame
    main_container = tk.Frame(self.root, bg="#f4f6f4")
    main_container.pack(fill="both", expand=True, padx=20, pady=15)

    # 2. LEFT PANEL: Input Form Card
    input_card = tk.LabelFrame(
        main_container,
        text=" New Transaction ",
        font=self.card_title_font,
        fg="#2e7d32",
        bg="#ffffff",
        bd=1,
        relief="solid",
        padx=15,
        pady=10,
    )
    input_card.pack(side="left", fill="both", expand=False, padx=(0, 10))

    # Date Input
    tk.Label(
        input_card,
        text="Date & Month:",
        font=self.main_font,
        bg="#ffffff",
        anchor="w",
    ).pack(fill="x", pady=(2, 2))
    self.date_entry = tk.Entry(
        input_card, font=self.main_font, bd=1, relief="solid"
    )
    today_str = datetime.now().strftime("%d-%b-%Y")
    self.date_entry.insert(0, today_str)
    self.date_entry.pack(fill="x", pady=(0, 8))

    # Customer Name
    tk.Label(
        input_card,
        text="Customer Name:",
        font=self.main_font,
        bg="#ffffff",
        anchor="w",
    ).pack(fill="x", pady=(2, 2))
    self.cust_name_entry = tk.Entry(
        input_card, font=self.main_font, bd=1, relief="solid"
    )
    self.cust_name_entry.pack(fill="x", pady=(0, 8))

    # Product Dropdown
    tk.Label(
        input_card,
        text="Select Product:",
        font=self.main_font,
        bg="#ffffff",
        anchor="w",
    ).pack(fill="x", pady=(2, 2))
    self.products = {
        "Full Cream Milk (Ltr)": 66.0,
        "Toned Milk (Ltr)": 54.0,
        "Fresh Paneer (Kg)": 440.0,
        "Pure Desi Ghee (Kg)": 650.0,
        "Fresh Curd / Dahi (Kg)": 70.0,
        "Butter (500g)": 275.0,
        "Sweets / Rabri (Kg)": 400.0,
    }

    product_names = list(self.products.keys())
    default_product = product_names[0]  # First item string

    self.product_var = tk.StringVar(value=default_product)

    self.product_dropdown = ttk.OptionMenu(
        input_card,
        self.product_var,
        default_product,
        *product_names,
        command=self._update_rate,
    )
    self.product_dropdown.pack(fill="x", pady=(0, 8))

    # Quantity
    tk.Label(
        input_card,
        text="Quantity:",
        font=self.main_font,
        bg="#ffffff",
        anchor="w",
    ).pack(fill="x", pady=(2, 2))
    self.qty_entry = tk.Entry(
        input_card, font=self.main_font, bd=1, relief="solid"
    )
    self.qty_entry.insert(0, "1")
    self.qty_entry.pack(fill="x", pady=(0, 8))

    # Rate per Unit
    tk.Label(
        input_card,
        text="Rate (₹):",
        font=self.main_font,
        bg="#ffffff",
        anchor="w",
    ).pack(fill="x", pady=(2, 2))
    self.rate_entry = tk.Entry(
        input_card, font=self.main_font, bd=1, relief="solid"
    )
    self.rate_entry.insert(0, str(self.products[self.product_var.get()]))
    self.rate_entry.pack(fill="x", pady=(0, 12))

    # Action Buttons
    btn_frame = tk.Frame(input_card, bg="#ffffff")
    btn_frame.pack(fill="x", pady=5)

    add_btn = tk.Button(
        btn_frame,
        text="➕ Add Item",
        font=("Segoe UI", 10, "bold"),
        bg="#2e7d32",
        fg="#ffffff",
        activebackground="#1b5e20",
        activeforeground="#ffffff",
        bd=0,
        pady=6,
        cursor="hand2",
        command=self.add_item,
    )
    add_btn.pack(fill="x", pady=(0, 4))

    gen_btn = tk.Button(
        btn_frame,
        text="🧾 Generate Bill",
        font=("Segoe UI", 10, "bold"),
        bg="#0288d1",
        fg="#ffffff",
        activebackground="#01579b",
        activeforeground="#ffffff",
        bd=0,
        pady=6,
        cursor="hand2",
        command=self.generate_receipt,
    )
    gen_btn.pack(fill="x", pady=(0, 4))

    pay_btn = tk.Button(
        btn_frame,
        text="💳 Online Payment",
        font=("Segoe UI", 10, "bold"),
        bg="#7b1fa2",
        fg="#ffffff",
        activebackground="#4a148c",
        activeforeground="#ffffff",
        bd=0,
        pady=6,
        cursor="hand2",
        command=self.open_online_payment,
    )
    pay_btn.pack(fill="x", pady=(0, 4))

    print_btn = tk.Button(
        btn_frame,
        text="🖨️ Print Bill (Chrome / PDF)",
        font=("Segoe UI", 10, "bold"),
        bg="#f57c00",
        fg="#ffffff",
        activebackground="#e65100",
        activeforeground="#ffffff",
        bd=0,
        pady=6,
        cursor="hand2",
        command=self.print_bill_chrome,
    )
    print_btn.pack(fill="x", pady=(0, 4))

    clear_btn = tk.Button(
        btn_frame,
        text="🗑️ Reset All",
        font=("Segoe UI", 9),
        bg="#e0e0e0",
        fg="#333333",
        activebackground="#d6d6d6",
        bd=0,
        pady=5,
        cursor="hand2",
        command=self.reset_all,
    )
    clear_btn.pack(fill="x")

    # 3. RIGHT PANEL: Receipt Display Frame
    output_card = tk.LabelFrame(
        main_container,
        text=" Bill Receipt & Preview ",
        font=self.card_title_font,
        fg="#2e7d32",
        bg="#ffffff",
        bd=1,
        relief="solid",
        padx=10,
        pady=10,
    )
    output_card.pack(side="right", fill="both", expand=True)

    text_container = tk.Frame(output_card, bg="#ffffff")
    text_container.pack(fill="both", expand=True)

    self.output_text = tk.Text(
        text_container,
        font=("Consolas", 11),
        bg="#fafafa",
        fg="#2c3e50",
        bd=0,
        padx=15,
        pady=12,
        wrap="none",
        selectbackground="#c8e6c9",
    )

    scrollbar_y = ttk.Scrollbar(
        text_container, orient="vertical", command=self.output_text.yview
    )
    scrollbar_x = ttk.Scrollbar(
        output_card, orient="horizontal", command=self.output_text.xview
    )
    self.output_text.configure(
        yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set
    )

    scrollbar_y.pack(side="right", fill="y")
    self.output_text.pack(side="left", fill="both", expand=True)
    scrollbar_x.pack(fill="x")

    # Creative Text Formatting Tags
    self.output_text.tag_config(
        "header",
        font=("Segoe UI", 15, "bold"),
        foreground="#1b5e20",
        justify="center",
    )
    self.output_text.tag_config(
        "subheader",
        font=("Segoe UI", 10, "italic"),
        foreground="#555555",
        justify="center",
    )
    self.output_text.tag_config(
        "divider", font=("Consolas", 11), foreground="#a1a1a1", justify="center"
    )
    self.output_text.tag_config(
        "info_header",
        font=("Consolas", 11, "bold"),
        foreground="#2e7d32",
        background="#e8f5e9",
    )
    self.output_text.tag_config(
        "total",
        font=("Consolas", 12, "bold"),
        foreground="#1b5e20",
        background="#e8f5e9",
    )
    self.output_text.tag_config(
        "signature",
        font=("Segoe UI", 11, "italic"),
        foreground="#1b5e20",
        justify="left",
    )
    self.output_text.tag_config(
        "footer",
        font=("Segoe UI", 10, "bold"),
        foreground="#2e7d32",
        justify="center",
    )

    self.show_welcome_screen()

  def _update_rate(self, selected_product):
    rate = self.products.get(selected_product, 0.0)
    self.rate_entry.delete(0, tk.END)
    self.rate_entry.insert(0, str(rate))

  def add_item(self):
    item = self.product_var.get()
    try:
      qty = float(self.qty_entry.get())
      rate = float(self.rate_entry.get())
    except ValueError:
      messagebox.showerror(
          "Invalid Input", "Please enter valid numbers for Qty & Rate."
      )
      return

    if qty <= 0 or rate < 0:
      messagebox.showwarning(
          "Warning", "Quantity and Rate must be greater than zero."
      )
      return

    total = qty * rate
    self.bill_items.append({
        "item": item,
        "qty": qty,
        "rate": rate,
        "total": total,
    })
    messagebox.showinfo("Success", f"Added '{item}' to current bill!")
    self.generate_receipt()

  def generate_receipt(self):
    customer = self.cust_name_entry.get().strip() or "Valued Customer"
    date_val = self.date_entry.get().strip() or datetime.now().strftime(
        "%d-%b-%Y"
    )

    self.output_text.config(state="normal")
    self.output_text.delete("1.0", tk.END)

    # Receipt Header
    self.output_text.insert(
        tk.END, "✨ SHARMA DAIRY & FOODS ✨\n", "header"
    )
    self.output_text.insert(
        tk.END, "Purity You Can Trust | Daily Fresh Supply\n", "subheader"
    )
    self.output_text.insert(
        tk.END, "=================================================\n", "divider"
    )
    self.output_text.insert(
        tk.END,
        f" Date: {date_val:<18} Customer: {customer:<12}\n",
        "info_header",
    )
    self.output_text.insert(
        tk.END, "-------------------------------------------------\n", "divider"
    )

    if not self.bill_items:
      self.output_text.insert(
          tk.END, "\n   [ No items added yet. Add items on the left ]\n\n"
      )
      grand_total = 0.0
    else:
      self.output_text.insert(
          tk.END, f" {'Item':<22} {'Qty':<6} {'Rate':<8} {'Total (₹)':<8}\n"
      )
      self.output_text.insert(
          tk.END,
          "-------------------------------------------------\n",
          "divider",
      )

      grand_total = 0.0
      for row in self.bill_items:
        item_name = (
            row["item"][:20] + ".." if len(row["item"]) > 22 else row["item"]
        )
        self.output_text.insert(
            tk.END,
            f" {item_name:<22} {row['qty']:<6.1f} {row['rate']:<8.1f}"
            f" {row['total']:<8.2f}\n",
        )
        grand_total += row["total"]

      self.output_text.insert(
          tk.END,
          "=================================================\n",
          "divider",
      )
      self.output_text.insert(
          tk.END, f" GRAND TOTAL AMOUNT        : ₹ {grand_total:>9.2f} \n", "total"
      )
      self.output_text.insert(
          tk.END,
          "=================================================\n",
          "divider",
      )

    # Insert Dummy Signature Image (embedded, or external override if present)
    self.output_text.insert(tk.END, "\n\n")
    try:
      img = self._get_sig_photo_image()
      # Allow a larger signature before downscaling (was 180x60)
      if img.width() > 260 or img.height() > 90:
        scale_w = max(1, img.width() // 240)
        scale_h = max(1, img.height() // 85)
        scale = max(scale_w, scale_h)
        img = img.subsample(scale, scale)
      self.sig_photo = img
      # Mark the start of this block so the image + line can be left-aligned
      # with the "signature" tag (justify="left"), matching the
      # "Authorized Biller Sign" text below it.
      self.output_text.mark_set("sig_line_start", tk.END)
      self.output_text.image_create(tk.END, image=self.sig_photo)
      self.output_text.insert(tk.END, "\n")
      self.output_text.tag_add("signature", "sig_line_start", tk.END)
    except Exception:
      self.output_text.insert(
          tk.END,
          "~~~~~~~~~~~~~~~~~~~~~~~~~\n",
          "signature",
      )

    self.output_text.insert(
        tk.END,
        "✍️ Authorized Biller Sign\n",
        "signature",
    )
    self.output_text.insert(
        tk.END, "( Sharma Dairy Store )\n", "signature"
    )

    self.output_text.insert(
        tk.END, "\n\n      Thank you for shopping with us! 🙏\n", "footer"
    )
    self.output_text.config(state="disabled")
    return grand_total

  def open_online_payment(self):
    """Opens a pop-up dialog for Online Payment / UPI QR Code."""
    if not self.bill_items:
      messagebox.showwarning(
          "No Items", "Please add items to the bill before initiating payment."
      )
      return

    total_amount = sum(item["total"] for item in self.bill_items)

    pay_win = tk.Toplevel(self.root)
    pay_win.title("Online Payment - Sharma Dairy")
    pay_win.geometry("380x440")
    pay_win.configure(bg="#ffffff")
    pay_win.grab_set()

    tk.Label(
        pay_win,
        text="💳 UPI / Online Payment",
        font=("Segoe UI", 14, "bold"),
        fg="#7b1fa2",
        bg="#ffffff",
    ).pack(pady=(15, 5))

    tk.Label(
        pay_win,
        text=f"Amount Payable: ₹ {total_amount:.2f}",
        font=("Segoe UI", 12, "bold"),
        fg="#1b5e20",
        bg="#ffffff",
    ).pack(pady=5)

    qr_frame = tk.Frame(
        pay_win, bg="#ffffff", bd=2, relief="groove", width=180, height=180
    )
    qr_frame.pack_propagate(False)
    qr_frame.pack(pady=10)

    try:
      img = self._get_qr_photo_image()
      if img.width() > 160 or img.height() > 160:
        scale_w = max(1, img.width() // 150)
        scale_h = max(1, img.height() // 150)
        scale = max(scale_w, scale_h)
        img = img.subsample(scale, scale)
      self.qr_photo = img
      qr_label = tk.Label(qr_frame, image=self.qr_photo, bg="#ffffff")
      qr_label.pack(expand=True)
    except Exception:
      tk.Label(
          qr_frame,
          text="[ 📱 Dummy QR Code ]\n\nScan with GPay / PhonePe / Paytm",
          font=("Segoe UI", 9, "italic"),
          fg="#4a148c",
          bg="#f3e5f5",
          justify="center",
      ).pack(expand=True)

    tk.Label(
        pay_win,
        text="UPI ID: sharmadairy@upi",
        font=("Consolas", 10, "bold"),
        fg="#333333",
        bg="#ffffff",
    ).pack(pady=2)

    def confirm_pay():
      messagebox.showinfo(
          "Payment Successful",
          f"Payment of ₹{total_amount:.2f} received via Online UPI!",
      )
      pay_win.destroy()

    tk.Button(
        pay_win,
        text="✅ Confirm Payment Received",
        font=("Segoe UI", 10, "bold"),
        bg="#2e7d32",
        fg="#ffffff",
        bd=0,
        pady=8,
        padx=15,
        cursor="hand2",
        command=confirm_pay,
    ).pack(pady=12)

  def print_bill_chrome(self):
    """Generates a PDF printable HTML document and opens in Google Chrome."""
    if not self.bill_items:
      messagebox.showwarning(
          "No Items", "Please add items to the bill before printing."
      )
      return

    customer = self.cust_name_entry.get().strip() or "Valued Customer"
    date_val = self.date_entry.get().strip() or datetime.now().strftime(
        "%d-%b-%Y"
    )

    qr_src = self._get_qr_img_src()
    sig_src = self._get_sig_img_src()

    items_html = ""
    grand_total = 0.0
    for idx, row in enumerate(self.bill_items, start=1):
      items_html += f"""
            <tr>
                <td>{idx}</td>
                <td>{row['item']}</td>
                <td>{row['qty']:.1f}</td>
                <td>₹ {row['rate']:.2f}</td>
                <td>₹ {row['total']:.2f}</td>
            </tr>
            """
      grand_total += row["total"]

    qr_img_tag = (
        f'<img src="{qr_src}" alt="QR Code" style="width: 110px; height:'
        ' 110px; border: 1px solid #ddd; padding: 4px; border-radius:'
        ' 4px;"><br><span style="font-size:11px; color:#555;">Scan to Pay via'
        " UPI</span>"
    )
    sig_img_tag = (
        f'<img src="{sig_src}" alt="Authorized Signature" style="max-height:'
        ' 60px; max-width: 180px; display: block; margin-left: auto;'
        ' margin-bottom: 5px;">'
    )

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Sharma Dairy - Bill Receipt</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #eef2f3;
            margin: 0;
            padding: 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .bill-card {{
            background: #ffffff;
            width: 100%;
            max-width: 650px;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            border-top: 6px solid #2e7d32;
        }}
        .header {{
            text-align: center;
            margin-bottom: 20px;
        }}
        .header h1 {{
            color: #2e7d32;
            margin: 0;
            font-size: 26px;
        }}
        .header p {{
            color: #666;
            margin: 4px 0;
            font-size: 14px;
            font-style: italic;
        }}
        .info-bar {{
            display: flex;
            justify-content: space-between;
            background-color: #f1f8e9;
            padding: 10px 15px;
            border-radius: 5px;
            margin-bottom: 20px;
            font-weight: 600;
            color: #1b5e20;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 15px;
        }}
        th, td {{
            padding: 10px 12px;
            text-align: left;
            border-bottom: 1px solid #e0e0e0;
        }}
        th {{
            background-color: #2e7d32;
            color: white;
            font-size: 14px;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        .total-box {{
            text-align: right;
            font-size: 18px;
            font-weight: bold;
            color: #1b5e20;
            background-color: #e8f5e9;
            padding: 12px;
            border-radius: 5px;
            margin-top: 10px;
        }}
        .bottom-section {{
            display: flex;
            justify-content: space-between;
            align-items: flex-end;
            margin-top: 30px;
        }}
        .qr-section {{
            text-align: center;
        }}
        .signature-section {{
            text-align: right;
        }}
        .signature-line {{
            display: inline-block;
            border-top: 1.5px dashed #2e7d32;
            padding-top: 5px;
            font-weight: bold;
            color: #2e7d32;
            width: 200px;
            text-align: center;
        }}
        .footer-note {{
            text-align: center;
            margin-top: 25px;
            font-size: 13px;
            color: #777;
        }}
        .btn-container {{
            margin-top: 25px;
            display: flex;
            gap: 15px;
            justify-content: center;
        }}
        .btn {{
            padding: 10px 25px;
            font-size: 15px;
            font-weight: bold;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            transition: 0.2s;
        }}
        .print-btn {{
            background-color: #2e7d32;
            color: white;
        }}
        .print-btn:hover {{
            background-color: #1b5e20;
        }}
        .close-btn {{
            background-color: #d32f2f;
            color: white;
        }}
        .close-btn:hover {{
            background-color: #9a0007;
        }}
        @media print {{
            body {{
                background-color: white;
                padding: 0;
            }}
            .bill-card {{
                box-shadow: none;
                border: none;
                max-width: 100%;
            }}
            .no-print {{
                display: none !important;
            }}
        }}
    </style>
</head>
<body>

<div class="bill-card">
    <div class="header">
        <h1>🥛 SHARMA DAIRY & FOODS</h1>
        <p>Purity You Can Trust | Daily Fresh Dairy Supply</p>
    </div>

    <div class="info-bar">
        <span>📅 Date: {date_val}</span>
        <span>👤 Customer: {customer}</span>
    </div>

    <table>
        <thead>
            <tr>
                <th>#</th>
                <th>Item Name</th>
                <th>Qty</th>
                <th>Rate</th>
                <th>Total</th>
            </tr>
        </thead>
        <tbody>
            {items_html}
        </tbody>
    </table>

    <div class="total-box">
        GRAND TOTAL: ₹ {grand_total:.2f}
    </div>

    <div class="bottom-section">
        <div class="qr-section">
            {qr_img_tag}
        </div>
        <div class="signature-section">
            {sig_img_tag}
            <div class="signature-line">
                ✍️ Authorized Biller Sign<br>
                <span style="font-size:12px; font-weight:normal; color:#555;">( Sharma Dairy Store )</span>
            </div>
        </div>
    </div>

    <div class="footer-note">
        Thank you for shopping with Sharma Dairy! 🙏
    </div>

    <!-- Action Buttons -->
    <div class="btn-container no-print">
        <button class="btn print-btn" onclick="window.print()">🖨️ Print / Save as PDF</button>
        <button class="btn close-btn" onclick="window.close()">❌ Close</button>
    </div>
</div>

</body>
</html>"""

    file_path = os.path.abspath("dairy_bill.html")
    with open(file_path, "w", encoding="utf-8") as f:
      f.write(html_content)

    webbrowser.open(f"file://{file_path}")
    messagebox.showinfo(
        "Opened in Browser",
        "Bill generated with Signature & QR Code in Google Chrome!",
    )

  def show_welcome_screen(self):
    self.output_text.config(state="normal")
    self.output_text.delete("1.0", tk.END)
    self.output_text.insert(
        tk.END, "✨ SHARMA DAIRY MANAGEMENT ✨\n\n", "header"
    )
    self.output_text.insert(
        tk.END, "Welcome to the modernized billing portal.\n", "subheader"
    )
    self.output_text.insert(
        tk.END, "-------------------------------------------------\n", "divider"
    )
    self.output_text.insert(
        tk.END,
        " Features:\n"
        " 1. Editable Date & Month entry field\n"
        " 2. Add products & view live grand total\n"
        " 3. 💳 Online Payment popup (renders 'dummy qr.png')\n"
        " 4. 🖨️ Print Bill -> Opens PDF bill in Chrome\n"
        " 5. Renders 'dummy sig.png' above Authorized Biller Sign\n"
        " 6. Print & Close buttons at the bottom of Chrome bill\n",
    )
    self.output_text.config(state="disabled")

  def reset_all(self):
    self.bill_items.clear()
    self.cust_name_entry.delete(0, tk.END)
    self.qty_entry.delete(0, tk.END)
    self.qty_entry.insert(0, "1")
    self.date_entry.delete(0, tk.END)
    self.date_entry.insert(0, datetime.now().strftime("%d-%b-%Y"))
    self._update_rate(self.product_var.get())
    self.show_welcome_screen()


if __name__ == "__main__":
  root = tk.Tk()
  app = SharmaDairyApp(root)
  root.mainloop()
