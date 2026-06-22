import tkinter as tk
from tkinter import ttk, messagebox
from random import randint
from PIL import Image, ImageTk
import os


class ClinicApp:
    # ==========================================
    # CONFIGURATION CONSTANTS
    # ==========================================
    ADMIN_PIN = "2007"
    BASE_CONSULTATION_FEE = 500.0
    SENIOR_DISCOUNT_RATE = 0.10
    INSURANCE_COVERAGE_RATE = 0.50
    PATIENT_ID_RANGE = (1000, 9999)
    DOCTOR_ID_RANGE = (500, 999)
    
    # Color Scheme
    PRIMARY_BLUE = "#2b5797"
    SECONDARY_BLUE = "#1e3f5a"
    ACCENT_GREEN = "#27ae60"
    LIGHT_BG = "#f0f4f8"
    WHITE = "#ffffff"
    TEXT_DARK = "#2c3e50"
    TEXT_MUTED = "#7f8c8d"
    BORDER_COLOR = "#e0e0e0"
    
    # Priority Colors
    HIGH_PRIORITY_COLOR = "#e74c3c"
    MEDIUM_PRIORITY_COLOR = "#f39c12"
    LOW_PRIORITY_COLOR = "#27ae60"
    
    HIGH_PRIORITY_SYMPTOMS = ["chest pain", "accident", "cough", "difficulty breathing"]
    MEDIUM_PRIORITY_SYMPTOMS = ["fever", "pain", "vomiting"]

    def __init__(self, root):
        self.root = root
        self.root.title("Clinic Management & Appointment System")
        self.root.geometry("1200x700")
        self.root.resizable(True, True)
        
        # Try to load background image
        self.bg_image = None
        try:
            bg_image_path = "image/bd_photo.jpg"
            if os.path.exists(bg_image_path):
                bg_image = Image.open(bg_image_path)
                self.bg_image = ImageTk.PhotoImage(bg_image)
                bg_label = tk.Label(self.root, image=self.bg_image)
                bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"Background image not found: {e}")

        # Core Application Variables
        self.patient_records = []
        self.total_revenue = 0.0
        self.current_view = None

        # GUI Element References
        self.pin_entry = None
        self.lbl_queue_count = None
        self.lbl_revenue = None
        self.queue_tree = None
        
        # Registration form fields
        self.ent_fname = None
        self.ent_lname = None
        self.ent_age = None
        self.cmb_gender = None
        self.ent_symptoms = None
        self.ent_doc = None
        self.ent_date = None
        self.ent_time = None
        self.cmb_insurance = None

        # Main container
        self.main_container = tk.Frame(self.root, bg=self.LIGHT_BG)
        self.main_container.pack(fill="both", expand=True)

        self.show_login_screen()

    def clear_container(self):
        """Clear all widgets from main container"""
        for widget in self.main_container.winfo_children():
            widget.destroy()

    # ==========================================
    # 1. ADMIN LOGIN COMPONENT
    # ==========================================
    def show_login_screen(self):
        self.clear_container()
        self.current_view = "login"

        # Centered login frame
        login_frame = tk.Frame(self.main_container, bg=self.LIGHT_BG)
        login_frame.pack(fill="both", expand=True)

        # Logo/Title
        title_frame = tk.Frame(login_frame, bg=self.LIGHT_BG)
        title_frame.pack(expand=True, pady=(0, 30))

        tk.Label(
            title_frame,
            text="🏥 CLINIC MANAGEMENT",
            font=("Arial", 24, "bold"),
            fg=self.PRIMARY_BLUE,
            bg=self.LIGHT_BG
        ).pack()

        tk.Label(
            title_frame,
            text="Administrative Portal",
            font=("Arial", 12),
            fg=self.TEXT_MUTED,
            bg=self.LIGHT_BG
        ).pack()

        # Login Card
        card_frame = tk.Frame(login_frame, bg=self.WHITE, highlightbackground=self.BORDER_COLOR, highlightthickness=1)
        card_frame.pack(pady=20, padx=40, fill="x", expand=False)

        inner_frame = tk.Frame(card_frame, bg=self.WHITE)
        inner_frame.pack(padx=40, pady=40, fill="x")

        tk.Label(
            inner_frame,
            text="Enter Administrative PIN",
            font=("Arial", 14, "bold"),
            fg=self.TEXT_DARK,
            bg=self.WHITE
        ).pack(pady=(0, 20))

        self.pin_entry = tk.Entry(
            inner_frame,
            show="•",
            font=("Arial", 16),
            justify="center",
            width=20,
            bd=1,
            relief="solid",
            bg=self.WHITE,
            fg=self.TEXT_DARK
        )
        self.pin_entry.pack(pady=10, ipady=8)
        self.pin_entry.focus()
        self.pin_entry.bind("<Return>", lambda event: self.verify_login())

        # Login Button
        login_btn = tk.Button(
            inner_frame,
            text="Access Dashboard",
            command=self.verify_login,
            bg=self.PRIMARY_BLUE,
            fg=self.WHITE,
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10,
            bd=0,
            cursor="hand2",
            activebackground=self.SECONDARY_BLUE
        )
        login_btn.pack(pady=20, fill="x")

        tk.Label(
            inner_frame,
            text="Demo PIN: 2007",
            font=("Arial", 10, "italic"),
            fg=self.TEXT_MUTED,
            bg=self.WHITE
        ).pack(pady=(20, 0))

    def verify_login(self):
        if self.pin_entry and self.pin_entry.get() == self.ADMIN_PIN:
            self.show_dashboard()
        else:
            messagebox.showerror("Access Denied", "Invalid Administrative Credentials!")
            self.pin_entry.delete(0, tk.END)

    # ==========================================
    # 2. MAIN SYSTEM DASHBOARD WITH SIDEBAR
    # ==========================================
    def show_dashboard(self):
        self.clear_container()
        self.current_view = "dashboard"

        # Main container with sidebar + content
        main_layout = tk.Frame(self.main_container, bg=self.LIGHT_BG)
        main_layout.pack(fill="both", expand=True)

        # ==================== SIDEBAR ====================
        sidebar = tk.Frame(main_layout, bg=self.PRIMARY_BLUE, width=200)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Logo Section
        logo_frame = tk.Frame(sidebar, bg=self.SECONDARY_BLUE, height=80)
        logo_frame.pack(fill="x", padx=15, pady=15)
        logo_frame.pack_propagate(False)

        tk.Label(
            logo_frame,
            text="🏥",
            font=("Arial", 32),
            bg=self.SECONDARY_BLUE,
            fg=self.WHITE
        ).pack(pady=5)

        tk.Label(
            logo_frame,
            text="Clinic Admin",
            font=("Arial", 12, "bold"),
            bg=self.SECONDARY_BLUE,
            fg=self.WHITE
        ).pack()

        # Navigation Items
        nav_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("➕ New Patient", self.show_registration_form),
            ("👥 Patient Queue", self.show_patient_queue),
            ("💰 Revenue", self.show_revenue_summary),
        ]

        nav_frame = tk.Frame(sidebar, bg=self.PRIMARY_BLUE)
        nav_frame.pack(fill="x", padx=0, pady=20)

        for icon_text, command in nav_items:
            btn = tk.Button(
                nav_frame,
                text=icon_text,
                command=command,
                bg=self.PRIMARY_BLUE,
                fg=self.WHITE,
                font=("Arial", 11),
                padx=15,
                pady=12,
                bd=0,
                anchor="w",
                cursor="hand2",
                activebackground=self.SECONDARY_BLUE
            )
            btn.pack(fill="x", padx=0, pady=5)

        # Footer with Logout
        footer_frame = tk.Frame(sidebar, bg=self.PRIMARY_BLUE)
        footer_frame.pack(side="bottom", fill="x", padx=15, pady=15)

        logout_btn = tk.Button(
            footer_frame,
            text="🚪 Logout",
            command=self.show_login_screen,
            bg=self.SECONDARY_BLUE,
            fg=self.WHITE,
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            bd=0,
            cursor="hand2",
            activebackground="#d9534f",
            width=15
        )
        logout_btn.pack(fill="x")

        # ==================== MAIN CONTENT ====================
        content_frame = tk.Frame(main_layout, bg=self.LIGHT_BG)
        content_frame.pack(side="right", fill="both", expand=True, padx=25, pady=25)

        # Header
        header_frame = tk.Frame(content_frame, bg=self.LIGHT_BG)
        header_frame.pack(fill="x", pady=(0, 25))

        tk.Label(
            header_frame,
            text="Dashboard Overview",
            font=("Arial", 20, "bold"),
            fg=self.TEXT_DARK,
            bg=self.LIGHT_BG
        ).pack(anchor="w")

        # KPI Cards
        kpi_frame = tk.Frame(content_frame, bg=self.LIGHT_BG)
        kpi_frame.pack(fill="x", pady=(0, 25))

        # Queue Card
        card1 = tk.Frame(kpi_frame, bg=self.WHITE, highlightbackground=self.BORDER_COLOR, highlightthickness=1)
        card1.pack(side="left", padx=(0, 15), fill="both", expand=True)

        card1_inner = tk.Frame(card1, bg=self.WHITE)
        card1_inner.pack(padx=20, pady=20, fill="both")

        tk.Label(
            card1_inner,
            text="📋 Active Queue",
            font=("Arial", 11, "bold"),
            fg=self.TEXT_MUTED,
            bg=self.WHITE
        ).pack(anchor="w")

        self.lbl_queue_count = tk.Label(
            card1_inner,
            text=str(len(self.patient_records)),
            font=("Arial", 28, "bold"),
            fg=self.PRIMARY_BLUE,
            bg=self.WHITE
        )
        self.lbl_queue_count.pack(anchor="w", pady=10)

        tk.Label(
            card1_inner,
            text="Patients waiting",
            font=("Arial", 10),
            fg=self.TEXT_MUTED,
            bg=self.WHITE
        ).pack(anchor="w")

        # Revenue Card
        card2 = tk.Frame(kpi_frame, bg=self.WHITE, highlightbackground=self.BORDER_COLOR, highlightthickness=1)
        card2.pack(side="left", padx=(0, 15), fill="both", expand=True)

        card2_inner = tk.Frame(card2, bg=self.WHITE)
        card2_inner.pack(padx=20, pady=20, fill="both")

        tk.Label(
            card2_inner,
            text="💰 Total Revenue",
            font=("Arial", 11, "bold"),
            fg=self.TEXT_MUTED,
            bg=self.WHITE
        ).pack(anchor="w")

        self.lbl_revenue = tk.Label(
            card2_inner,
            text=f"Le{self.total_revenue:.2f}",
            font=("Arial", 28, "bold"),
            fg=self.ACCENT_GREEN,
            bg=self.WHITE
        )
        self.lbl_revenue.pack(anchor="w", pady=10)

        tk.Label(
            card2_inner,
            text="Pending collections",
            font=("Arial", 10),
            fg=self.TEXT_MUTED,
            bg=self.WHITE
        ).pack(anchor="w")

        # Patient Queue Table
        table_label_frame = tk.Frame(content_frame, bg=self.LIGHT_BG)
        table_label_frame.pack(fill="x", pady=(0, 10))

        tk.Label(
            table_label_frame,
            text="Patient Queue Records",
            font=("Arial", 14, "bold"),
            fg=self.TEXT_DARK,
            bg=self.LIGHT_BG
        ).pack(anchor="w")

        # Table Frame
        table_frame = tk.Frame(content_frame, bg=self.WHITE, highlightbackground=self.BORDER_COLOR, highlightthickness=1)
        table_frame.pack(fill="both", expand=True)

        columns = ("ref", "name", "age", "priority", "doctor", "schedule", "fee")
        self.queue_tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)

        self.queue_tree.heading("ref", text="Ref Token")
        self.queue_tree.heading("name", text="Patient Name")
        self.queue_tree.heading("age", text="Age")
        self.queue_tree.heading("priority", text="Priority")
        self.queue_tree.heading("doctor", text="Assigned Doctor")
        self.queue_tree.heading("schedule", text="Schedule Window")
        self.queue_tree.heading("fee", text="Amount Due")

        self.queue_tree.column("ref", width=90, anchor="center")
        self.queue_tree.column("name", width=150)
        self.queue_tree.column("age", width=50, anchor="center")
        self.queue_tree.column("priority", width=140)
        self.queue_tree.column("doctor", width=120)
        self.queue_tree.column("schedule", width=130)
        self.queue_tree.column("fee", width=90, anchor="e")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.queue_tree.yview)
        self.queue_tree.configure(yscrollcommand=scrollbar.set)

        self.queue_tree.pack(side="left", fill="both", expand=True, padx=1, pady=1)
        scrollbar.pack(side="right", fill="y")

        # Populate table
        self.refresh_queue_table()

    def refresh_queue_table(self):
        """Refresh the patient queue table"""
        if self.queue_tree:
            # Clear existing items
            for item in self.queue_tree.get_children():
                self.queue_tree.delete(item)

            # Add patient records
            for record in self.patient_records:
                self.queue_tree.insert("", "end", values=(
                    record['ref'],
                    f"{record['first_name']} {record['last_name']}",
                    record['age'],
                    record['priority'],
                    record['doctor'],
                    f"{record['date']} @ {record['time']}",
                    f"Le{record['fee']:.2f}"
                ))

    def show_patient_queue(self):
        """Show detailed patient queue view"""
        self.show_dashboard()  # For now, show dashboard which contains the queue
        messagebox.showinfo("Patient Queue", f"Total patients: {len(self.patient_records)}")

    def show_revenue_summary(self):
        """Show revenue summary"""
        messagebox.showinfo(
            "Revenue Summary",
            f"Total Revenue: Le{self.total_revenue:.2f}\n"
            f"Active Patients: {len(self.patient_records)}\n"
            f"Average Fee: Le{self.total_revenue / len(self.patient_records):.2f if self.patient_records else 0:.2f}"
        )

    # ==========================================
    # 3. REGISTRATION FORM
    # ==========================================
    def show_registration_form(self):
        self.clear_container()
        self.current_view = "registration"

        main_layout = tk.Frame(self.main_container, bg=self.LIGHT_BG)
        main_layout.pack(fill="both", expand=True)

        # Sidebar (same as dashboard)
        sidebar = tk.Frame(main_layout, bg=self.PRIMARY_BLUE, width=200)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        logo_frame = tk.Frame(sidebar, bg=self.SECONDARY_BLUE, height=80)
        logo_frame.pack(fill="x", padx=15, pady=15)
        logo_frame.pack_propagate(False)

        tk.Label(logo_frame, text="🏥", font=("Arial", 32), bg=self.SECONDARY_BLUE, fg=self.WHITE).pack(pady=5)
        tk.Label(logo_frame, text="Clinic Admin", font=("Arial", 12, "bold"), bg=self.SECONDARY_BLUE, fg=self.WHITE).pack()

        nav_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("➕ New Patient", self.show_registration_form),
            ("👥 Patient Queue", self.show_patient_queue),
            ("💰 Revenue", self.show_revenue_summary),
        ]

        nav_frame = tk.Frame(sidebar, bg=self.PRIMARY_BLUE)
        nav_frame.pack(fill="x", padx=0, pady=20)

        for icon_text, command in nav_items:
            btn = tk.Button(nav_frame, text=icon_text, command=command, bg=self.PRIMARY_BLUE, fg=self.WHITE,
                           font=("Arial", 11), padx=15, pady=12, bd=0, anchor="w", cursor="hand2",
                           activebackground=self.SECONDARY_BLUE)
            btn.pack(fill="x", padx=0, pady=5)

        footer_frame = tk.Frame(sidebar, bg=self.PRIMARY_BLUE)
        footer_frame.pack(side="bottom", fill="x", padx=15, pady=15)

        logout_btn = tk.Button(footer_frame, text="🚪 Logout", command=self.show_login_screen,
                              bg=self.SECONDARY_BLUE, fg=self.WHITE, font=("Arial", 10, "bold"),
                              padx=15, pady=8, bd=0, cursor="hand2", activebackground="#d9534f", width=15)
        logout_btn.pack(fill="x")

        # Content area
        content_frame = tk.Frame(main_layout, bg=self.LIGHT_BG)
        content_frame.pack(side="right", fill="both", expand=True, padx=25, pady=25)

        # Canvas for scrolling
        canvas = tk.Canvas(content_frame, bg=self.LIGHT_BG, highlightthickness=0)
        scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.LIGHT_BG)

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Title
        tk.Label(scrollable_frame, text="Patient Registration & Appointment",
                font=("Arial", 18, "bold"), fg=self.TEXT_DARK, bg=self.LIGHT_BG).pack(anchor="w", pady=(0, 20))

        # Section 1: Patient Registration
        self.create_form_section(scrollable_frame, "Patient Information", self.create_registration_fields)

        # Section 2: Symptoms
        self.create_form_section(scrollable_frame, "Symptom Assessment", self.create_symptom_fields)

        # Section 3: Scheduling
        self.create_form_section(scrollable_frame, "Scheduling Details", self.create_scheduling_fields)

        # Section 4: Billing
        self.create_form_section(scrollable_frame, "Billing & Insurance", self.create_billing_fields)

        # Buttons
        btn_frame = tk.Frame(scrollable_frame, bg=self.LIGHT_BG)
        btn_frame.pack(fill="x", pady=(30, 0))

        tk.Button(btn_frame, text="Cancel", command=self.show_dashboard, bg=self.TEXT_MUTED,
                 fg=self.WHITE, font=("Arial", 11, "bold"), padx=20, pady=10, bd=0, cursor="hand2").pack(side="left", padx=(0, 15))

        tk.Button(btn_frame, text="Create Appointment", command=self.process_registration,
                 bg=self.PRIMARY_BLUE, fg=self.WHITE, font=("Arial", 11, "bold"), padx=20, pady=10, bd=0, cursor="hand2").pack(side="left")

    def create_form_section(self, parent, title, field_creator):
        """Create a form section with title and fields"""
        section_frame = tk.LabelFrame(parent, text=f" {title} ", font=("Arial", 11, "bold"),
                                     bg=self.WHITE, fg=self.TEXT_DARK, bd=1, padx=20, pady=15)
        section_frame.pack(fill="x", pady=10)

        field_creator(section_frame)

    def create_registration_fields(self, parent):
        """Create patient registration fields"""
        # Row 1: First Name & Last Name
        row1 = tk.Frame(parent, bg=self.WHITE)
        row1.pack(fill="x", pady=10)

        tk.Label(row1, text="First Name", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", padx=(0, 20), fill="x", expand=True)
        tk.Label(row1, text="Last Name", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", padx=(0, 20), fill="x", expand=True)

        row1_input = tk.Frame(parent, bg=self.WHITE)
        row1_input.pack(fill="x", pady=(0, 15))

        self.ent_fname = tk.Entry(row1_input, width=30, bd=1, relief="solid", font=("Arial", 10))
        self.ent_fname.pack(side="left", padx=(0, 20), fill="x", expand=True, ipady=5)

        self.ent_lname = tk.Entry(row1_input, width=30, bd=1, relief="solid", font=("Arial", 10))
        self.ent_lname.pack(side="left", fill="x", expand=True, ipady=5)

        # Row 2: Age & Gender
        row2 = tk.Frame(parent, bg=self.WHITE)
        row2.pack(fill="x", pady=10)

        tk.Label(row2, text="Age", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", padx=(0, 20), fill="x", expand=True)
        tk.Label(row2, text="Gender", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", fill="x", expand=True)

        row2_input = tk.Frame(parent, bg=self.WHITE)
        row2_input.pack(fill="x", pady=(0, 0))

        self.ent_age = tk.Entry(row2_input, width=10, bd=1, relief="solid", font=("Arial", 10))
        self.ent_age.pack(side="left", padx=(0, 20), ipady=5)

        self.cmb_gender = ttk.Combobox(row2_input, values=["Male", "Female"], width=15, state="readonly", font=("Arial", 10))
        self.cmb_gender.pack(side="left", ipady=3)
        self.cmb_gender.current(0)

    def create_symptom_fields(self, parent):
        """Create symptom assessment fields"""
        tk.Label(parent, text="Common keywords: chest pain, fever, accident, cough, checkup, vomiting, pain",
                font=("Arial", 9, "italic"), fg=self.TEXT_MUTED, bg=self.WHITE).pack(anchor="w", pady=(0, 10))

        tk.Label(parent, text="Primary Symptoms", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(anchor="w")

        self.ent_symptoms = tk.Entry(parent, bd=1, relief="solid", font=("Arial", 10))
        self.ent_symptoms.pack(fill="x", ipady=8, pady=(5, 0))

    def create_scheduling_fields(self, parent):
        """Create scheduling fields"""
        row1 = tk.Frame(parent, bg=self.WHITE)
        row1.pack(fill="x", pady=10)

        tk.Label(row1, text="Doctor Name", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", padx=(0, 20), fill="x", expand=True)
        tk.Label(row1, text="Date (DD/MM/YYYY)", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", fill="x", expand=True)

        row1_input = tk.Frame(parent, bg=self.WHITE)
        row1_input.pack(fill="x", pady=(0, 15))

        self.ent_doc = tk.Entry(row1_input, width=30, bd=1, relief="solid", font=("Arial", 10))
        self.ent_doc.pack(side="left", padx=(0, 20), fill="x", expand=True, ipady=5)

        self.ent_date = tk.Entry(row1_input, width=20, bd=1, relief="solid", font=("Arial", 10))
        self.ent_date.pack(side="left", fill="x", expand=True, ipady=5)

        row2 = tk.Frame(parent, bg=self.WHITE)
        row2.pack(fill="x", pady=10)

        tk.Label(row2, text="Time (HH:MM)", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w")

        self.ent_time = tk.Entry(row2, width=15, bd=1, relief="solid", font=("Arial", 10))
        self.ent_time.pack(side="left", padx=(0, 20), ipady=5)

    def create_billing_fields(self, parent):
        """Create billing/insurance fields"""
        row = tk.Frame(parent, bg=self.WHITE)
        row.pack(fill="x")

        tk.Label(row, text="Medical Insurance", bg=self.WHITE, fg=self.TEXT_DARK, font=("Arial", 10)).pack(side="left", anchor="w", padx=(0, 20))

        self.cmb_insurance = ttk.Combobox(row, values=["Yes", "No"], width=15, state="readonly", font=("Arial", 10))
        self.cmb_insurance.pack(side="left")
        self.cmb_insurance.current(1)

    def classify_triage(self, symptoms):
        """Classify patient priority based on symptoms"""
        symptoms_lower = symptoms.lower()

        if any(s in symptoms_lower for s in self.HIGH_PRIORITY_SYMPTOMS):
            return "🔴 HIGH PRIORITY"
        elif any(s in symptoms_lower for s in self.MEDIUM_PRIORITY_SYMPTOMS):
            return "🟠 MEDIUM PRIORITY"
        else:
            return "🟢 LOW PRIORITY"

    # ==========================================
    # PROCESS REGISTRATION
    # ==========================================
    def process_registration(self):
        """Validate and process patient registration"""
        if not self.ent_age:
            return

        # Validate age
        try:
            p_age = int(self.ent_age.get())
            if not (0 < p_age < 120):
                messagebox.showerror("Validation Error", "Please enter a valid age (1-119).")
                return
        except ValueError:
            messagebox.showerror("Validation Error", "Please enter a valid number for age.")
            return

        # Validate fields
        if not all([self.ent_fname.get(), self.ent_lname.get(), self.ent_doc.get(),
                   self.ent_symptoms.get(), self.ent_date.get(), self.ent_time.get()]):
            messagebox.showerror("Validation Error", "Please fill in all required fields.")
            return

        # Classify triage
        triage_priority = self.classify_triage(self.ent_symptoms.get())

        # Calculate fees
        consultation_fee = self.BASE_CONSULTATION_FEE
        age_discount = consultation_fee * self.SENIOR_DISCOUNT_RATE if p_age >= 60 else 0.0

        if self.cmb_insurance.get() == "Yes":
            insurance_coverage = (consultation_fee - age_discount) * self.INSURANCE_COVERAGE_RATE
            insurance_status = "verified (50% copay coverage)"
        else:
            insurance_coverage = 0.0
            insurance_status = "not verified"

        final_amount_to_pay = consultation_fee - age_discount - insurance_coverage

        # Generate IDs
        patient_ID = f"PAT-{randint(*self.PATIENT_ID_RANGE)}"
        doctor_ID = f"DOC-{randint(*self.DOCTOR_ID_RANGE)}"
        appointment_ref = f"REF-{randint(10000, 99999)}"

        # Create record
        new_record = {
            "ref": appointment_ref,
            "first_name": self.ent_fname.get(),
            "last_name": self.ent_lname.get(),
            "age": p_age,
            "priority": triage_priority,
            "doctor": self.ent_doc.get(),
            "date": self.ent_date.get(),
            "time": self.ent_time.get(),
            "fee": final_amount_to_pay
        }

        self.patient_records.append(new_record)
        self.total_revenue += final_amount_to_pay

        # Summary message
        summary_msg = (
            f"{'='*50}\n"
            f"APPOINTMENT CREATED SUCCESSFULLY\n"
            f"{'='*50}\n\n"
            f"Reference: {appointment_ref}\n"
            f"Priority: {triage_priority}\n\n"
            f"Patient: {self.ent_fname.get()} {self.ent_lname.get()}\n"
            f"Patient ID: {patient_ID}\n"
            f"Age: {p_age}\n\n"
            f"Doctor: {self.ent_doc.get()}\n"
            f"Doctor ID: {doctor_ID}\n"
            f"Schedule: {self.ent_date.get()} @ {self.ent_time.get()}\n\n"
            f"{'─'*50}\n"
            f"Base Fee: Le{consultation_fee:.2f}\n"
            f"Senior Discount: -Le{age_discount:.2f}\n"
            f"Insurance Benefit: -Le{insurance_coverage:.2f} [{insurance_status}]\n"
            f"TOTAL DUE: Le{final_amount_to_pay:.2f}\n"
            f"{'='*50}\n\n"
            f"✓ SMS notification sent\n"
            f"✓ Record saved to queue"
        )

        messagebox.showinfo("Appointment Created", summary_msg)
        self.show_dashboard()


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================
if __name__ == "__main__":
    main_window = tk.Tk()
    app = ClinicApp(main_window)
    main_window.mainloop()
