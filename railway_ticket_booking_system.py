"""
RAILWAY TICKET BOOKING SYSTEM
-----------------------------
A beginner-friendly, single-file Tkinter demonstration.

Run:
    python railway_booking.py

Notes:
- Accounts and bookings are stored in memory. They reset when the app closes.
- This is an educational simulation, not a connection to Indian Railways.
- If more than one ticket is requested, the entered passenger details are
  repeated for each ticket. A real booking system would collect each
  passenger's details separately.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from dataclasses import dataclass
from typing import Dict, List, Optional


# ---------------------------------------------------------------------------
# Data classes: these represent the main objects in our railway system.
# ---------------------------------------------------------------------------

@dataclass
class Passenger:
    """Stores the details of one passenger."""
    name: str
    age: int
    gender: str
    phone: str


class Account:
    """Stores a user's login credentials (demo only; no password hashing)."""

    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password


class Berth:
    """Represents a berth/seat allocated to a passenger."""

    def __init__(self, berth_type: str, seat_number: str):
        self.berth_type = berth_type
        self.seat_number = seat_number


class Coach:
    """Keeps capacity, fare and booking counters for one travel class."""

    def __init__(self, class_code: str, class_name: str, capacity: int,
                 fare: float, rac_quota: int = 5):
        self.class_code = class_code
        self.class_name = class_name
        self.capacity = capacity
        self.fare = fare
        self.rac_quota = rac_quota
        self.confirmed_count = 0
        self.rac_count = 0
        self.waitlist_count = 0

    @property
    def seats_remaining(self) -> int:
        """Number of confirmed seats still available."""
        return max(0, self.capacity - self.confirmed_count)

    @property
    def rac_remaining(self) -> int:
        """Number of RAC places still available."""
        return max(0, self.rac_quota - self.rac_count)


class Train:
    """A train contains a collection of coaches/classes."""

    def __init__(self, number: str, name: str, source: str, destination: str,
                 coaches: Dict[str, Coach]):
        self.number = number
        self.name = name
        self.source = source
        self.destination = destination
        self.coaches = coaches


class Ticket:
    """Stores a booking result for one passenger."""

    def __init__(self, pnr: str, train: Train, passenger: Passenger,
                 class_code: str, berth: Optional[Berth], status: str,
                 waitlist_number: Optional[int] = None):
        self.pnr = pnr
        self.train = train
        self.passenger = passenger
        self.class_code = class_code
        self.berth = berth
        self.status = status
        self.waitlist_number = waitlist_number


# ---------------------------------------------------------------------------
# Main application
# ---------------------------------------------------------------------------

class RailwayBookingApp:
    """Controls the GUI, validation, accounts, trains and ticket bookings."""

    CLASS_INFO = {
        "1AC": ("First AC", 1200),
        "2AC": ("Second AC", 900),
        "3AC": ("Third AC", 650),
        "SL": ("Sleeper", 350),
        "GEN": ("General", 150),
    }

    # A simplified berth sequence inspired by common Indian Railways patterns.
    # The sequence repeats for each block of eight seats.
    BERTH_SEQUENCE = [
        "Lower Berth", "Middle Berth", "Upper Berth",
        "Lower Berth", "Middle Berth", "Upper Berth",
        "Side Lower Berth", "Side Upper Berth"
    ]

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Railway Ticket Booking System")
        self.root.geometry("1180x760")
        self.root.minsize(980, 650)

        self.accounts: Dict[str, Account] = {}
        self.current_user: Optional[str] = None
        self.trains = self.create_sample_trains()
        self.tickets: List[Ticket] = []
        self.pnr_counter = 100001

        self.configure_style()
        self.show_login_screen()

    # ---------------------------- Setup helpers ----------------------------

    def configure_style(self):
        """Apply a clean ttk theme and consistent widget styling."""
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background="#f3f6fb")
        style.configure("TLabel", background="#f3f6fb",
                        font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 22, "bold"),
                        foreground="#17365d")
        style.configure("Heading.TLabel", font=("Segoe UI", 13, "bold"),
                        foreground="#17365d")
        style.configure("TButton", font=("Segoe UI", 10, "bold"),
                        padding=(10, 7))
        style.configure("Primary.TButton", background="#1769aa",
                        foreground="white")
        style.map("Primary.TButton",
                  background=[("active", "#0e4f83")],
                  foreground=[("active", "white")])
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=27)
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        style.configure("TLabelframe", background="#f3f6fb")
        style.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"),
                        foreground="#17365d")

    def create_sample_trains(self) -> List[Train]:
        """Create sample trains with separate capacity and fare per class."""
        trains = []
        sample_data = [
            ("12727", "Godavari Express", "Hyderabad", "Visakhapatnam"),
            ("12760", "Charminar Express", "Hyderabad", "Chennai"),
            ("12603", "Hyderabad Express", "Hyderabad", "Bengaluru"),
            ("17015", "Visakha Express", "Bhubaneswar", "Hyderabad"),
        ]

        for number, name, source, destination in sample_data:
            coaches = {}
            for code, (class_name, fare) in self.CLASS_INFO.items():
                # Different classes have different capacities.
                capacity = {
                    "1AC": 8, "2AC": 12, "3AC": 20,
                    "SL": 30, "GEN": 40
                }[code]
                coaches[code] = Coach(code, class_name, capacity, fare,
                                      rac_quota=5)
            trains.append(Train(number, name, source, destination, coaches))
        return trains

    def clear_window(self):
        """Remove all widgets before showing another screen."""
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_header(self, parent, subtitle: str):
        """Display the common application heading."""
        ttk.Label(parent, text="RAILWAY TICKET BOOKING",
                  style="Title.TLabel").pack(anchor="w", pady=(0, 3))
        ttk.Label(parent, text=subtitle).pack(anchor="w", pady=(0, 15))

    # ------------------------------ Login UI -------------------------------

    def show_login_screen(self):
        """Show login and account creation controls."""
        self.clear_window()
        outer = ttk.Frame(self.root, padding=35)
        outer.pack(fill="both", expand=True)

        self.make_header(outer, "Sign in or create a demo account")
        card = ttk.LabelFrame(outer, text="Account Login", padding=22)
        card.pack(anchor="center", ipadx=25, ipady=12, pady=30)

        ttk.Label(card, text="Username").grid(row=0, column=0, sticky="w",
                                               padx=8, pady=8)
        self.login_username = tk.StringVar()
        ttk.Entry(card, textvariable=self.login_username, width=32).grid(
            row=0, column=1, padx=8, pady=8)

        ttk.Label(card, text="Password").grid(row=1, column=0, sticky="w",
                                               padx=8, pady=8)
        self.login_password = tk.StringVar()
        ttk.Entry(card, textvariable=self.login_password, show="•",
                  width=32).grid(row=1, column=1, padx=8, pady=8)

        ttk.Button(card, text="Login", style="Primary.TButton",
                   command=self.login).grid(row=2, column=0, columnspan=2,
                                            sticky="ew", padx=8, pady=(15, 7))
        ttk.Button(card, text="Create New Account",
                   command=self.create_account).grid(
                       row=3, column=0, columnspan=2, sticky="ew", padx=8)

        ttk.Label(outer,
                  text="Demo note: create an account first. Data is not saved "
                       "after the application closes.",
                  foreground="#5b6573").pack(anchor="center", pady=10)

    def create_account(self):
        """Validate and create a new in-memory account."""
        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:
            messagebox.showerror("Missing details",
                                 "Enter both username and password.")
            return
        if len(username) < 4:
            messagebox.showerror("Invalid username",
                                 "Username must contain at least 4 characters.")
            return
        if len(password) < 6:
            messagebox.showerror("Weak password",
                                 "Password must contain at least 6 characters.")
            return
        if username in self.accounts:
            messagebox.showerror("Account exists",
                                 "That username is already registered.")
            return

        self.accounts[username] = Account(username, password)
        messagebox.showinfo("Account created",
                            "Account created successfully. You can now log in.")

    def login(self):
        """Check credentials and open the booking dashboard."""
        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:
            messagebox.showerror("Missing details",
                                 "Enter your username and password.")
            return
        account = self.accounts.get(username)
        if account is None or account.password != password:
            messagebox.showerror("Login failed",
                                 "Incorrect username or password.")
            return

        self.current_user = username
        self.show_dashboard()

    # ----------------------------- Dashboard UI ----------------------------

    def show_dashboard(self):
        """Build the train list, booking form and booked-ticket table."""
        self.clear_window()
        main = ttk.Frame(self.root, padding=18)
        main.pack(fill="both", expand=True)

        top = ttk.Frame(main)
        top.pack(fill="x")
        ttk.Label(top, text="Railway Booking Dashboard",
                  style="Title.TLabel").pack(side="left")
        ttk.Label(top, text=f"Logged in: {self.current_user}").pack(
            side="right", padx=10)
        ttk.Button(top, text="Logout", command=self.logout).pack(side="right")

        ttk.Label(main,
                  text="Choose a train and class, enter passenger details, "
                       "then book your ticket.").pack(anchor="w", pady=(4, 12))

        # Train availability table.
        train_frame = ttk.LabelFrame(main, text="Available Trains", padding=9)
        train_frame.pack(fill="x", pady=(0, 12))

        train_columns = ("number", "name", "source", "destination",
                         "1AC", "2AC", "3AC", "SL", "GEN")
        self.train_tree = ttk.Treeview(train_frame, columns=train_columns,
                                       show="headings", height=4)
        headings = {
            "number": "Train No.", "name": "Train Name",
            "source": "Source", "destination": "Destination",
            "1AC": "1AC Seats", "2AC": "2AC Seats",
            "3AC": "3AC Seats", "SL": "SL Seats", "GEN": "GEN Seats"
        }
        widths = {"number": 80, "name": 160, "source": 115,
                  "destination": 125, "1AC": 75, "2AC": 75,
                  "3AC": 75, "SL": 75, "GEN": 75}
        for col in train_columns:
            self.train_tree.heading(col, text=headings[col])
            self.train_tree.column(col, width=widths[col], anchor="center")
        self.train_tree.pack(fill="x")
        self.train_tree.bind("<<TreeviewSelect>>", self.on_train_selected)

        # Booking controls.
        booking_frame = ttk.LabelFrame(main, text="Book Tickets", padding=12)
        booking_frame.pack(fill="x", pady=(0, 12))

        self.selected_train_var = tk.StringVar()
        self.class_var = tk.StringVar()
        self.berth_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.gender_var = tk.StringVar(value="Male")
        self.phone_var = tk.StringVar()
        self.count_var = tk.StringVar(value="1")
        self.fare_var = tk.StringVar(value="Select a train and class")

        # Row one: train, class, berth and ticket count.
        ttk.Label(booking_frame, text="Train").grid(row=0, column=0,
                                                    sticky="w", padx=5, pady=5)
        self.train_combo = ttk.Combobox(
            booking_frame, textvariable=self.selected_train_var,
            state="readonly", width=24,
            values=[f"{t.number} - {t.name}" for t in self.trains])
        self.train_combo.grid(row=1, column=0, padx=5, pady=4, sticky="ew")
        self.train_combo.bind("<<ComboboxSelected>>", self.on_train_combo)

        ttk.Label(booking_frame, text="Class of Travel").grid(
            row=0, column=1, sticky="w", padx=5, pady=5)
        self.class_combo = ttk.Combobox(
            booking_frame, textvariable=self.class_var, state="readonly",
            width=14, values=list(self.CLASS_INFO.keys()))
        self.class_combo.grid(row=1, column=1, padx=5, pady=4, sticky="ew")
        self.class_combo.bind("<<ComboboxSelected>>", self.on_class_selected)

        ttk.Label(booking_frame, text="Berth Preference").grid(
            row=0, column=2, sticky="w", padx=5, pady=5)
        self.berth_combo = ttk.Combobox(
            booking_frame, textvariable=self.berth_var, state="readonly",
            width=20)
        self.berth_combo.grid(row=1, column=2, padx=5, pady=4, sticky="ew")

        ttk.Label(booking_frame, text="Number of Tickets").grid(
            row=0, column=3, sticky="w", padx=5, pady=5)
        self.count_spin = ttk.Spinbox(
            booking_frame, from_=1, to=6, textvariable=self.count_var,
            width=8)
        self.count_spin.grid(row=1, column=3, padx=5, pady=4, sticky="w")

        # Row two: passenger details.
        ttk.Label(booking_frame, text="Passenger Name").grid(
            row=2, column=0, sticky="w", padx=5, pady=(12, 5))
        ttk.Entry(booking_frame, textvariable=self.name_var).grid(
            row=3, column=0, padx=5, pady=4, sticky="ew")

        ttk.Label(booking_frame, text="Age (1–120)").grid(
            row=2, column=1, sticky="w", padx=5, pady=(12, 5))
        ttk.Entry(booking_frame, textvariable=self.age_var).grid(
            row=3, column=1, padx=5, pady=4, sticky="ew")

        ttk.Label(booking_frame, text="Gender").grid(
            row=2, column=2, sticky="w", padx=5, pady=(12, 5))
        self.gender_combo = ttk.Combobox(
            booking_frame, textvariable=self.gender_var, state="readonly",
            values=["Male", "Female", "Other"])
        self.gender_combo.grid(row=3, column=2, padx=5, pady=4, sticky="ew")

        ttk.Label(booking_frame, text="Phone (10 digits)").grid(
            row=2, column=3, sticky="w", padx=5, pady=(12, 5))
        ttk.Entry(booking_frame, textvariable=self.phone_var).grid(
            row=3, column=3, padx=5, pady=4, sticky="ew")

        for column in range(4):
            booking_frame.columnconfigure(column, weight=1)

        bottom = ttk.Frame(booking_frame)
        bottom.grid(row=4, column=0, columnspan=4, sticky="ew", pady=(12, 0))
        ttk.Label(bottom, textvariable=self.fare_var,
                  foreground="#1769aa").pack(side="left")
        ttk.Button(bottom, text="Book Ticket(s)", style="Primary.TButton",
                   command=self.book_tickets).pack(side="right", padx=4)
        ttk.Button(bottom, text="Clear Form",
                   command=self.clear_booking_form).pack(side="right", padx=4)

        # Booked tickets table.
        ticket_frame = ttk.LabelFrame(main, text="Booked Tickets", padding=9)
        ticket_frame.pack(fill="both", expand=True)

        ticket_columns = ("pnr", "train", "class", "name", "age", "gender",
                          "berth", "seat", "status")
        self.ticket_tree = ttk.Treeview(ticket_frame, columns=ticket_columns,
                                        show="headings", height=7)
        ticket_headings = {
            "pnr": "PNR", "train": "Train No.", "class": "Class",
            "name": "Passenger Name", "age": "Age", "gender": "Gender",
            "berth": "Berth Type", "seat": "Berth/Seat No.",
            "status": "Status"
        }
        ticket_widths = {"pnr": 85, "train": 85, "class": 65, "name": 145,
                         "age": 45, "gender": 65, "berth": 135,
                         "seat": 105, "status": 75}
        for col in ticket_columns:
            self.ticket_tree.heading(col, text=ticket_headings[col])
            self.ticket_tree.column(col, width=ticket_widths[col],
                                    anchor="center")
        self.ticket_tree.pack(fill="both", expand=True)

        self.refresh_train_table()
        self.refresh_ticket_table()

    def logout(self):
        """Return to the login screen."""
        self.current_user = None
        self.show_login_screen()

    # ------------------------- Train/class selection -----------------------

    def get_selected_train(self) -> Optional[Train]:
        """Return the Train object currently selected in the train combobox."""
        value = self.selected_train_var.get()
        if not value:
            return None
        train_number = value.split(" - ", 1)[0]
        return next((train for train in self.trains
                     if train.number == train_number), None)

    def on_train_selected(self, _event=None):
        """Sync the train combobox when a row is selected in the table."""
        selection = self.train_tree.selection()
        if not selection:
            return
        train_number = self.train_tree.item(selection[0], "values")[0]
        train = next((t for t in self.trains if t.number == train_number), None)
        if train:
            self.selected_train_var.set(f"{train.number} - {train.name}")

    def on_train_combo(self, _event=None):
        """Update fare and berth options after choosing a train."""
        self.update_fare_display()

    def on_class_selected(self, _event=None):
        """Show only berth types allowed for the selected class."""
        class_code = self.class_var.get()
        if class_code == "GEN":
            # General class does not use reserved berth allocation.
            self.berth_combo.configure(values=[])
            self.berth_var.set("Not applicable")
        else:
            allowed = self.allowed_berths(class_code)
            self.berth_combo.configure(values=["Auto Assign"] + allowed)
            self.berth_var.set("Auto Assign")
        self.update_fare_display()

    def allowed_berths(self, class_code: str) -> List[str]:
        """Return berth preferences valid for the selected class."""
        if class_code in ("1AC", "2AC"):
            return ["Lower Berth", "Upper Berth",
                    "Side Lower Berth", "Side Upper Berth"]
        if class_code in ("3AC", "SL"):
            return ["Lower Berth", "Middle Berth", "Upper Berth",
                    "Side Lower Berth", "Side Upper Berth"]
        return []

    def update_fare_display(self):
        """Display the selected class fare and remaining confirmed seats."""
        train = self.get_selected_train()
        class_code = self.class_var.get()
        if not train or class_code not in train.coaches:
            self.fare_var.set("Select a train and class")
            return
        coach = train.coaches[class_code]
        self.fare_var.set(
            f"Fare: ₹{coach.fare:.0f} per ticket  |  "
            f"Confirmed seats remaining: {coach.seats_remaining}  |  "
            f"RAC remaining: {coach.rac_remaining}"
        )

    # ----------------------------- Validation -----------------------------

    def validate_booking_form(self):
        """Validate every field and return parsed values or None."""
        name = self.name_var.get().strip()
        age_text = self.age_var.get().strip()
        gender = self.gender_var.get().strip()
        phone = self.phone_var.get().strip()
        class_code = self.class_var.get().strip()
        berth_preference = self.berth_var.get().strip()
        count_text = self.count_var.get().strip()
        train = self.get_selected_train()

        if not train:
            messagebox.showerror("Validation error", "Please select a train.")
            return None
        if not name or not age_text or not gender or not phone:
            messagebox.showerror("Validation error",
                                 "Please fill in all passenger details.")
            return None
        if any(char.isdigit() for char in name):
            messagebox.showerror("Invalid name",
                                 "Passenger name should not contain numbers.")
            return None
        try:
            age = int(age_text)
        except ValueError:
            messagebox.showerror("Invalid age", "Age must be a whole number.")
            return None
        if not 1 <= age <= 120:
            messagebox.showerror("Invalid age",
                                 "Age must be between 1 and 120.")
            return None
        if len(phone) != 10 or not phone.isdigit():
            messagebox.showerror("Invalid phone",
                                 "Phone number must contain exactly 10 digits.")
            return None
        if gender not in ("Male", "Female", "Other"):
            messagebox.showerror("Invalid gender", "Please select a gender.")
            return None
        if class_code not in self.CLASS_INFO:
            messagebox.showerror("Invalid class",
                                 "Please select a valid travel class.")
            return None
        try:
            count = int(count_text)
        except ValueError:
            messagebox.showerror("Invalid ticket count",
                                 "Number of tickets must be a whole number.")
            return None
        if not 1 <= count <= 6:
            messagebox.showerror("Invalid ticket count",
                                 "You can book between 1 and 6 tickets at once.")
            return None
        if class_code == "GEN":
            if berth_preference not in ("Not applicable", ""):
                messagebox.showerror("Invalid berth",
                                     "Berths are not available in General class.")
                return None
        elif berth_preference not in (["Auto Assign"] +
                                      self.allowed_berths(class_code)):
            messagebox.showerror("Invalid berth",
                                 "Please select a valid berth preference.")
            return None

        return train, Passenger(name, age, gender, phone), class_code, count, berth_preference

    # ------------------------------ Booking -------------------------------

    def allocate_berth(self, class_code: str, seat_number: int,
                       preference: str) -> Berth:
        """Allocate a valid berth using a repeating seat-number sequence."""
        sequence = self.BERTH_SEQUENCE[(seat_number - 1) % 8]

        # 1AC and 2AC do not offer middle berths in this simulation.
        if class_code in ("1AC", "2AC") and sequence == "Middle Berth":
            sequence = "Upper Berth"

        # A manual preference is accepted when it is valid for the class.
        if preference != "Auto Assign" and preference in self.allowed_berths(class_code):
            berth_type = preference
        else:
            berth_type = sequence

        return Berth(berth_type, str(seat_number))

    def book_tickets(self):
        """Create CNF, RAC or WL tickets based on the class availability."""
        values = self.validate_booking_form()
        if values is None:
            return

        train, passenger, class_code, count, preference = values
        coach = train.coaches[class_code]
        created_tickets = []

        for _ in range(count):
            pnr = str(self.pnr_counter)
            self.pnr_counter += 1

            if coach.confirmed_count < coach.capacity:
                # Confirmed seat available.
                coach.confirmed_count += 1
                seat_no = coach.confirmed_count
                if class_code == "GEN":
                    berth = Berth("General Seat", str(seat_no))
                else:
                    berth = self.allocate_berth(class_code, seat_no, preference)
                status = "CNF"
                ticket = Ticket(pnr, train, passenger, class_code, berth, status)

            elif coach.rac_count < coach.rac_quota:
                # Confirmed seats are full, but RAC quota remains.
                coach.rac_count += 1
                berth = Berth("RAC berth (shared)", f"RAC-{coach.rac_count}")
                ticket = Ticket(pnr, train, passenger, class_code, berth, "RAC")

            else:
                # Both confirmed and RAC quotas are full.
                coach.waitlist_count += 1
                wl_number = coach.waitlist_count
                ticket = Ticket(pnr, train, passenger, class_code, None,
                                "WL", wl_number)

            self.tickets.append(ticket)
            created_tickets.append(ticket)

        self.refresh_train_table()
        self.refresh_ticket_table()
        self.update_fare_display()

        # Summarize each ticket's actual allocation in the success message.
        summary_lines = []
        for ticket in created_tickets:
            if ticket.status == "WL":
                summary_lines.append(
                    f"PNR {ticket.pnr}: Waitlisted, WL Number "
                    f"{ticket.waitlist_number}")
            else:
                summary_lines.append(
                    f"PNR {ticket.pnr}: {ticket.status} in {class_code}, "
                    f"Berth: {ticket.berth.berth_type}, "
                    f"Seat: {ticket.berth.seat_number}")

        total_fare = coach.fare * count
        messagebox.showinfo(
            "Booking result",
            "Booking processed successfully.\n\n" +
            "\n".join(summary_lines) +
            f"\n\nTotal fare: ₹{total_fare:.0f}"
        )

    # ------------------------------ Tables ---------------------------------

    def refresh_train_table(self):
        """Refresh train availability, including each class's seat count."""
        if not hasattr(self, "train_tree"):
            return
        for item in self.train_tree.get_children():
            self.train_tree.delete(item)

        for train in self.trains:
            values = [
                train.number, train.name, train.source, train.destination,
                train.coaches["1AC"].seats_remaining,
                train.coaches["2AC"].seats_remaining,
                train.coaches["3AC"].seats_remaining,
                train.coaches["SL"].seats_remaining,
                train.coaches["GEN"].seats_remaining,
            ]
            self.train_tree.insert("", "end", values=values)

    def refresh_ticket_table(self):
        """Show all tickets created during this application session."""
        if not hasattr(self, "ticket_tree"):
            return
        for item in self.ticket_tree.get_children():
            self.ticket_tree.delete(item)

        for ticket in self.tickets:
            berth_type = ticket.berth.berth_type if ticket.berth else "—"
            seat_number = ticket.berth.seat_number if ticket.berth else "—"
            if ticket.status == "WL":
                seat_number = f"WL-{ticket.waitlist_number}"

            self.ticket_tree.insert(
                "", "end",
                values=(
                    ticket.pnr, ticket.train.number, ticket.class_code,
                    ticket.passenger.name, ticket.passenger.age,
                    ticket.passenger.gender, berth_type, seat_number,
                    ticket.status
                )
            )

    def clear_booking_form(self):
        """Clear passenger details and booking selections."""
        self.name_var.set("")
        self.age_var.set("")
        self.gender_var.set("Male")
        self.phone_var.set("")
        self.count_var.set("1")
        self.class_var.set("")
        self.berth_var.set("")
        self.fare_var.set("Select a train and class")


# ---------------------------------------------------------------------------
# Program entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = RailwayBookingApp(root)
    root.mainloop()
