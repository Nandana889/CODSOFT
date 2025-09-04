import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk

class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact):
        self.contacts.append(contact)

    def get_contacts(self):
        return self.contacts

    def search_contacts(self, query):
        query = query.lower()
        return [c for c in self.contacts if query in c.name.lower() or query in c.phone]

    def update_contact(self, idx, contact):
        self.contacts[idx] = contact

    def delete_contact(self, idx):
        del self.contacts[idx]

class ContactBookUI:
    def __init__(self, root):
        self.book = ContactBook()
        self.root = root
        self.root.title("Contact Book")
        self.root.geometry("600x400")
        self.set_dark_theme()
        self.create_widgets()

    def set_dark_theme(self):
        self.bg_color = "#181818"
        self.fg_color = "#f5f5f5"
        self.entry_bg = "#222222"
        self.entry_fg = "#f5f5f5"
        self.btn_bg = "#282828"
        self.btn_fg = "#f5f5f5"
        self.highlight = "#444444"
        self.root.configure(bg=self.bg_color)
        style = ttk.Style()
        style.theme_use('default')
        style.configure("Treeview",
                        background=self.bg_color,
                        foreground=self.fg_color,
                        fieldbackground=self.bg_color,
                        rowheight=28)
        style.map("Treeview", background=[('selected', self.highlight)])
        style.configure("Treeview.Heading", background=self.bg_color, foreground=self.fg_color)
        style.configure("TButton", background=self.btn_bg, foreground=self.btn_fg)
        style.map("TButton", background=[('active', self.highlight)])

    def create_widgets(self):
        # Search bar
        self.search_var = tk.StringVar()
        tk.Label(self.root, text="Search:", bg=self.bg_color, fg=self.fg_color).pack(anchor='nw', padx=10, pady=5)
        search_entry = tk.Entry(self.root, textvariable=self.search_var, bg=self.entry_bg, fg=self.entry_fg, insertbackground=self.entry_fg)
        search_entry.pack(anchor='nw', padx=10)
        search_entry.bind("<KeyRelease>", self.refresh_list)

        # Contact list
        self.tree = ttk.Treeview(self.root, columns=("Name", "Phone"), show='headings')
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.tree.bind("<Double-1>", self.view_contact)

        # Buttons
        btn_frame = tk.Frame(self.root, bg=self.bg_color)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Button(btn_frame, text="Add Contact", command=self.add_contact, bg=self.btn_bg, fg=self.btn_fg, activebackground=self.highlight).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Update Contact", command=self.update_contact, bg=self.btn_bg, fg=self.btn_fg, activebackground=self.highlight).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete Contact", command=self.delete_contact, bg=self.btn_bg, fg=self.btn_fg, activebackground=self.highlight).pack(side=tk.LEFT, padx=5)

        self.refresh_list()

    def refresh_list(self, event=None):
        query = self.search_var.get()
        contacts = self.book.search_contacts(query) if query else self.book.get_contacts()
        self.tree.delete(*self.tree.get_children())
        for idx, contact in enumerate(contacts):
            self.tree.insert('', 'end', iid=idx, values=(contact.name, contact.phone))

    def add_contact(self):
        data = self.contact_form()
        if data:
            contact = Contact(*data)
            self.book.add_contact(contact)
            self.refresh_list()

    def view_contact(self, event):
        selected = self.tree.focus()
        if selected:
            idx = int(selected)
            contact = self.book.get_contacts()[idx]
            info = f"Name: {contact.name}\nPhone: {contact.phone}\nEmail: {contact.email}\nAddress: {contact.address}"
            messagebox.showinfo("Contact Details", info)

    def update_contact(self):
        selected = self.tree.focus()
        if selected:
            idx = int(selected)
            contact = self.book.get_contacts()[idx]
            data = self.contact_form(contact)
            if data:
                self.book.update_contact(idx, Contact(*data))
                self.refresh_list()
        else:
            messagebox.showwarning("Select Contact", "Please select a contact to update.")

    def delete_contact(self):
        selected = self.tree.focus()
        if selected:
            idx = int(selected)
            if messagebox.askyesno("Delete", "Are you sure you want to delete this contact?"):
                self.book.delete_contact(idx)
                self.refresh_list()
        else:
            messagebox.showwarning("Select Contact", "Please select a contact to delete.")

    def contact_form(self, contact=None):
        form = tk.Toplevel(self.root)
        form.title("Contact Form")
        form.geometry("300x250")
        form.configure(bg=self.bg_color)
        name_var = tk.StringVar(value=contact.name if contact else "")
        phone_var = tk.StringVar(value=contact.phone if contact else "")
        email_var = tk.StringVar(value=contact.email if contact else "")
        address_var = tk.StringVar(value=contact.address if contact else "")

        tk.Label(form, text="Name:", bg=self.bg_color, fg=self.fg_color).pack(pady=5)
        name_entry = tk.Entry(form, textvariable=name_var, bg=self.entry_bg, fg=self.entry_fg, insertbackground=self.entry_fg)
        name_entry.pack()
        tk.Label(form, text="Phone:", bg=self.bg_color, fg=self.fg_color).pack(pady=5)
        phone_entry = tk.Entry(form, textvariable=phone_var, bg=self.entry_bg, fg=self.entry_fg, insertbackground=self.entry_fg)
        phone_entry.pack()
        tk.Label(form, text="Email:", bg=self.bg_color, fg=self.fg_color).pack(pady=5)
        email_entry = tk.Entry(form, textvariable=email_var, bg=self.entry_bg, fg=self.entry_fg, insertbackground=self.entry_fg)
        email_entry.pack()
        tk.Label(form, text="Address:", bg=self.bg_color, fg=self.fg_color).pack(pady=5)
        address_entry = tk.Entry(form, textvariable=address_var, bg=self.entry_bg, fg=self.entry_fg, insertbackground=self.entry_fg)
        address_entry.pack()

        result = []

        def submit():
            if not name_var.get() or not phone_var.get():
                messagebox.showerror("Error", "Name and Phone are required.")
                return
            result.extend([name_var.get(), phone_var.get(), email_var.get(), address_var.get()])
            form.destroy()

        tk.Button(form, text="Save", command=submit, bg=self.btn_bg, fg=self.btn_fg, activebackground=self.highlight).pack(pady=10)
        form.transient(self.root)
        form.grab_set()
        self.root.wait_window(form)
        return result if result else None

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBookUI(root)
    root.mainloop()