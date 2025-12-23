import tkinter as tk
from tkinter import messagebox, ttk

# ----------------- LINKED LIST STRUCTURES ----------------- #

class Provider:
    def __init__(self, name, service, city, contact):
        self.name = name
        self.service = service
        self.city = city
        self.contact = contact
        self.next = None


class Request:
    def __init__(self, customer, service, city, provider):
        self.customer = customer
        self.service = service
        self.city = city
        self.provider = provider
        self.status = "Pending"
        self.next = None


providers_head = None
requests_head = None


# ----------------- LINKED LIST OPERATIONS ----------------- #

def add_provider(name, service, city, contact):
    global providers_head
    new_node = Provider(name, service, city, contact)
    new_node.next = providers_head
    providers_head = new_node


def make_request(customer, service, city, provider):
    global requests_head
    new_node = Request(customer, service, city, provider)
    new_node.next = requests_head
    requests_head = new_node


def get_requests_for_provider(provider_name):
    global requests_head
    result = []
    temp = requests_head
    while temp:
        if temp.provider == provider_name:
            result.append(temp)
        temp = temp.next
    return result


def mark_request_completed(provider, customer):
    global requests_head
    temp = requests_head
    while temp:
        if temp.provider == provider and temp.customer == customer:
            temp.status = "Completed"
            return True
        temp = temp.next
    return False


def find_matching_providers(service, city):
    global providers_head
    result = []
    temp = providers_head
    while temp:
        if temp.service == service and temp.city == city:
            result.append(temp)
        temp = temp.next
    return result


# --------------------------- UI --------------------------- #

root = tk.Tk()
root.title("Service Management System")
root.geometry("600x500")


# ------------------------ ADD PROVIDER ------------------------ #

def open_add_provider():
    win = tk.Toplevel(root)
    win.title("Register Provider")
    win.geometry("400x400")

    tk.Label(win, text="Provider Name").pack()
    name = tk.Entry(win)
    name.pack()

    tk.Label(win, text="Service Type").pack()
    service = tk.Entry(win)
    service.pack()

    tk.Label(win, text="City").pack()
    city = tk.Entry(win)
    city.pack()

    tk.Label(win, text="Contact Number").pack()
    contact = tk.Entry(win)
    contact.pack()

    def save():
        if not (name.get() and service.get() and city.get() and contact.get()):
            messagebox.showwarning("Error", "All fields required")
            return

        add_provider(name.get(), service.get(), city.get(), contact.get())
        messagebox.showinfo("Success", "Provider Added Successfully")
        win.destroy()

    tk.Button(win, text="Save Provider", command=save).pack(pady=10)


# ------------------------ MAKE REQUEST ------------------------ #

def open_make_request():
    win = tk.Toplevel(root)
    win.title("Make Request")
    win.geometry("450x500")

    tk.Label(win, text="Customer Name").pack()
    c_name = tk.Entry(win)
    c_name.pack()

    tk.Label(win, text="Service Needed").pack()
    c_service = tk.Entry(win)
    c_service.pack()

    tk.Label(win, text="City").pack()
    c_city = tk.Entry(win)
    c_city.pack()

    result_box = tk.Listbox(win, width=40, height=6)
    result_box.pack(pady=10)

    tk.Label(win, text="Select Provider Name").pack()
    choose_provider = tk.Entry(win)
    choose_provider.pack()

    def search():
        result_box.delete(0, tk.END)
        matches = find_matching_providers(c_service.get(), c_city.get())
        if not matches:
            result_box.insert(tk.END, "No matching providers")
            return
        for p in matches:
            result_box.insert(tk.END, f"{p.name} (Contact: {p.contact})")

    tk.Button(win, text="Search Providers", command=search).pack(pady=5)

    def send_req():
        if not (c_name.get() and c_service.get() and c_city.get() and choose_provider.get()):
            messagebox.showwarning("Error", "All fields required")
            return
        make_request(c_name.get(), c_service.get(), c_city.get(), choose_provider.get())
        messagebox.showinfo("Success", "Request Sent")
        win.destroy()

    tk.Button(win, text="Send Request", command=send_req).pack(pady=10)


# ------------------------ VIEW REQUESTS ------------------------ #

def open_view_requests():
    win = tk.Toplevel(root)
    win.title("View My Requests")
    win.geometry("500x500")

    tk.Label(win, text="Enter Provider Name").pack()
    p_name = tk.Entry(win)
    p_name.pack()

    output = tk.Listbox(win, width=60, height=15)
    output.pack(pady=10)

    def show():
        output.delete(0, tk.END)
        reqs = get_requests_for_provider(p_name.get())
        if not reqs:
            output.insert(tk.END, "No requests found")
            return
        for r in reqs:
            output.insert(tk.END,
                f"Customer: {r.customer} | Service: {r.service} | City: {r.city} | Status: {r.status}"
            )

    tk.Button(win, text="Show Requests", command=show).pack(pady=5)


# ----------------------- MARK COMPLETED ------------------------ #

def open_mark_completed():
    win = tk.Toplevel(root)
    win.title("Mark Request Completed")
    win.geometry("400x300")

    tk.Label(win, text="Provider Name").pack()
    p_name = tk.Entry(win)
    p_name.pack()

    tk.Label(win, text="Customer Name").pack()
    c_name = tk.Entry(win)
    c_name.pack()

    def mark():
        if mark_request_completed(p_name.get(), c_name.get()):
            messagebox.showinfo("Success", "Request marked as completed")
        else:
            messagebox.showerror("Error", "No matching request found")

    tk.Button(win, text="Mark Completed", command=mark).pack(pady=10)


# ------------------------ MAIN MENU ------------------------ #

tk.Label(root, text="Service Management System", font=("Arial", 20)).pack(pady=20)

tk.Button(root, text="Register Provider", width=30, command=open_add_provider).pack(pady=10)
tk.Button(root, text="Make Request", width=30, command=open_make_request).pack(pady=10)
tk.Button(root, text="View My Requests", width=30, command=open_view_requests).pack(pady=10)
tk.Button(root, text="Mark Request Completed", width=30, command=open_mark_completed).pack(pady=10)

root.mainloop()
