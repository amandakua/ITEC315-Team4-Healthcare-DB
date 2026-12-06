import sqlite3
from flask import Flask, request, redirect, url_for, render_template_string, flash

app = Flask(__name__)
app.secret_key = "tchc_secret_key_2026"
DB_NAME = "/home/aamankw7/mysite/tchc_database.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


BASE_LAYOUT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Towson Community Healthcare Center — Clinical Portal</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: #f4f7f9; color: #2c3e50; margin: 0; padding: 0; }
        header { background: #1a4b84; color: white; padding: 18px 40px; display: flex; justify-content: space-between; align-items: center; }
        header h1 { margin: 0; font-size: 20px; }
        header span { font-size: 13px; background: #2c6cb8; padding: 5px 12px; border-radius: 12px; }
        nav { background: #123763; padding: 0 40px; display: flex; gap: 6px; border-bottom: 3px solid #2c6cb8; flex-wrap: wrap; }
        nav a { color: #dce7f5; text-decoration: none; padding: 13px 18px; font-size: 14px; font-weight: 600; transition: background 0.2s; }
        nav a:hover { background: #1e528f; color: white; }
        nav a.active { background: #2c6cb8; color: white; }
        .container { max-width: 1250px; margin: 28px auto; padding: 0 20px; }
        .alert { padding: 14px 18px; border-radius: 6px; margin-bottom: 20px; font-weight: 500; }
        .alert-success { background: #d4edda; color: #155724; border: 1px solid #c3e6cb; }
        .alert-error { background: #f8d7da; color: #721c24; border: 1px solid #f5c6cb; }
        .stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin-bottom: 25px; }
        .stat-box { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.07); border-left: 4px solid #1a4b84; }
        .stat-box h3 { margin: 0; font-size: 13px; color: #64748b; text-transform: uppercase; }
        .stat-box p { margin: 8px 0 0; font-size: 26px; font-weight: 700; color: #1a4b84; }
        .split-grid { display: grid; grid-template-columns: 380px 1fr; gap: 24px; align-items: start; }
        .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        @media (max-width: 900px) { .split-grid, .stats-grid, .grid-2 { grid-template-columns: 1fr; } }
        .card { background: white; padding: 22px; border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.08); margin-bottom: 24px; }
        h2 { margin-top: 0; font-size: 18px; color: #1a4b84; border-bottom: 2px solid #eef2f6; padding-bottom: 8px; }
        table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 14px; }
        th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid #e1e8ed; }
        th { background: #f8fafc; color: #34495e; font-weight: 600; }
        tr:hover { background: #f9fbfd; }
        form label { display: block; font-size: 13px; font-weight: 600; margin: 10px 0 4px; }
        form input, form select { width: 100%; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 5px; box-sizing: border-box; font-size: 14px; }
        .row-2 { display: flex; gap: 10px; }
        .row-2 > div { flex: 1; }
        button { background: #1a4b84; color: white; border: none; padding: 10px 16px; border-radius: 5px; cursor: pointer; font-size: 14px; font-weight: 600; margin-top: 16px; width: 100%; }
        button:hover { background: #143a66; }
        .search-bar { display: flex; gap: 10px; margin-bottom: 15px; }
        .search-bar input { flex: 1; padding: 9px 12px; border: 1px solid #cbd5e1; border-radius: 5px; font-size: 14px; }
        .search-bar button { width: auto; margin-top: 0; padding: 9px 18px; }
        .btn-clear { background: #64748b; color: white; text-decoration: none; padding: 9px 14px; border-radius: 5px; font-size: 14px; font-weight: 600; display: inline-flex; align-items: center; }
        .btn-clear:hover { background: #475569; }
        .patient-link { color: #1a4b84; font-weight: 600; text-decoration: none; }
        .patient-link:hover { text-decoration: underline; color: #2c6cb8; }
        .back-link { display: inline-block; margin-bottom: 16px; color: #1a4b84; font-weight: 600; text-decoration: none; }
        .back-link:hover { text-decoration: underline; }
        .badge { padding: 3px 8px; border-radius: 10px; font-size: 12px; font-weight: 600; }
        .badge-paid { background: #d4edda; color: #155724; }
        .badge-partial { background: #fff3cd; color: #856404; }
        .badge-pending { background: #f8d7da; color: #721c24; }
        .quick-links { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; }
        .quick-card { background: #f8fafc; border: 1px solid #e2e8f0; padding: 18px; border-radius: 8px; text-decoration: none; color: #1a4b84; font-weight: 600; text-align: center; transition: all 0.2s; }
        .quick-card:hover { background: #1a4b84; color: white; }
    </style>
</head>
<body>
    <header>
        <h1>Towson Community Healthcare Center — Clinical Portal</h1>
        <span>Team 4 • SQLite Live Interface</span>
    </header>

    <nav>
        <a href="{{ url_for('dashboard') }}" class="{% if active_tab == 'dashboard' %}active{% endif %}">Dashboard</a>
        <a href="{{ url_for('patients_page') }}" class="{% if active_tab == 'patients' %}active{% endif %}">Patients</a>
        <a href="{{ url_for('appointments_page') }}" class="{% if active_tab == 'appointments' %}active{% endif %}">Appointments</a>
        <a href="{{ url_for('billing_page') }}" class="{% if active_tab == 'billing' %}active{% endif %}">Billing & Payments</a>
        <a href="{{ url_for('clinical_page') }}" class="{% if active_tab == 'clinical' %}active{% endif %}">Clinical Records</a>
    </nav>

    <div class="container">
        {% with messages = get_flashed_messages(with_categories=true) %}
          {% if messages %}
            {% for category, message in messages %}
              <div class="alert alert-{{ category }}">{{ message }}</div>
            {% endfor %}
          {% endif %}
        {% endwith %}

        {{ content | safe }}
    </div>
</body>
</html>
"""


def render_page(active_tab, inner_html, **context):
    rendered_inner = render_template_string(inner_html, **context)
    return render_template_string(BASE_LAYOUT, active_tab=active_tab, content=rendered_inner)


@app.route("/")
def dashboard():
    conn = get_db_connection()
    patient_count = conn.execute("SELECT COUNT(*) FROM PATIENT").fetchone()[0]
    appt_count = conn.execute("SELECT COUNT(*) FROM APPOINTMENT").fetchone()[0]
    open_bills = conn.execute("SELECT COUNT(*) FROM BILLING_RECORD WHERE Payment_Status != 'Paid'").fetchone()[0]
    total_due = conn.execute("SELECT COALESCE(SUM(Remaining_Due), 0) FROM vw_Billing_Summary").fetchone()[0]
    conn.close()

    inner = """
    <div class="stats-grid">
        <div class="stat-box">
            <h3>Registered Patients</h3>
            <p>{{ patient_count }}</p>
        </div>
        <div class="stat-box">
            <h3>Total Appointments</h3>
            <p>{{ appt_count }}</p>
        </div>
        <div class="stat-box">
            <h3>Open / Unpaid Bills</h3>
            <p>{{ open_bills }}</p>
        </div>
        <div class="stat-box">
            <h3>Outstanding Patient Balance</h3>
            <p>${{ "%.2f"|format(total_due) }}</p>
        </div>
    </div>

    <div class="card">
        <h2>Select a Portal Task</h2>
        <div class="quick-links">
            <a href="{{ url_for('patients_page') }}" class="quick-card">Search & Register Patients</a>
            <a href="{{ url_for('appointments_page') }}" class="quick-card">Schedule & View Appointments</a>
            <a href="{{ url_for('billing_page') }}" class="quick-card">Record Payments & View Bills</a>
            <a href="{{ url_for('clinical_page') }}" class="quick-card">View Clinical & Rx History</a>
        </div>
    </div>
    """
    return render_page(
        "dashboard",
        inner,
        patient_count=patient_count,
        appt_count=appt_count,
        open_bills=open_bills,
        total_due=total_due,
    )


@app.route("/patients", methods=["GET", "POST"])
def patients_page():
    if request.method == "POST":
        try:
            conn = get_db_connection()
            conn.execute(
                """
                INSERT INTO PATIENT (
                    Patient_ID, First_Name, Last_Name, DOB, SSN, Gender,
                    Phone_Number, Street_Address, City, State, Zip_Code,
                    Emergency_Contact_Name, Emergency_Contact_Phone
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    int(request.form["patient_id"]),
                    request.form["first_name"].strip(),
                    request.form["last_name"].strip(),
                    request.form["dob"],
                    request.form["ssn"].strip(),
                    request.form["gender"],
                    request.form["phone_number"].strip(),
                    request.form["street_address"].strip(),
                    request.form["city"].strip(),
                    request.form["state"].strip().upper(),
                    request.form["zip_code"].strip(),
                    request.form["emergency_name"].strip(),
                    request.form["emergency_phone"].strip(),
                ),
            )
            conn.commit()
            conn.close()
            flash("New patient registered successfully!", "success")
        except sqlite3.IntegrityError as e:
            flash(f"Database Integrity Error (Blocked Invalid Input): {e}", "error")
        except Exception as e:
            flash(f"Error: {e}", "error")
        return redirect(url_for("patients_page"))

    search_query = request.args.get("q", "").strip()
    conn = get_db_connection()
    if search_query:
        like_term = f"%{search_query}%"
        patients = conn.execute(
            """
            SELECT * FROM PATIENT
            WHERE First_Name LIKE ?
               OR Last_Name LIKE ?
               OR (First_Name || ' ' || Last_Name) LIKE ?
               OR CAST(Patient_ID AS TEXT) LIKE ?
               OR Phone_Number LIKE ?
            ORDER BY Patient_ID
            """,
            (like_term, like_term, like_term, like_term, like_term),
        ).fetchall()
    else:
        patients = conn.execute("SELECT * FROM PATIENT ORDER BY Patient_ID").fetchall()
    conn.close()

    inner = """
    <div class="split-grid">
        <div class="card">
            <h2>Register New Patient</h2>
            <form method="POST">
                <div class="row-2">
                    <div>
                        <label>Patient ID</label>
                        <input type="number" name="patient_id" placeholder="e.g., 1007" required>
                    </div>
                    <div>
                        <label>Gender</label>
                        <select name="gender" required>
                            <option value="F">Female (F)</option>
                            <option value="M">Male (M)</option>
                            <option value="O">Other (O)</option>
                        </select>
                    </div>
                </div>

                <div class="row-2">
                    <div>
                        <label>First Name</label>
                        <input type="text" name="first_name" placeholder="First Name" required>
                    </div>
                    <div>
                        <label>Last Name</label>
                        <input type="text" name="last_name" placeholder="Last Name" required>
                    </div>
                </div>

                <div class="row-2">
                    <div>
                        <label>Date of Birth</label>
                        <input type="date" name="dob" required>
                    </div>
                    <div>
                        <label>SSN</label>
                        <input type="text" name="ssn" placeholder="9 digits" required>
                    </div>
                </div>

                <label>Phone Number</label>
                <input type="text" name="phone_number" placeholder="410-555-0199" required>

                <label>Street Address</label>
                <input type="text" name="street_address" placeholder="8000 York Rd" required>

                <div class="row-2">
                    <div>
                        <label>City</label>
                        <input type="text" name="city" value="Towson" required>
                    </div>
                    <div>
                        <label>State & Zip</label>
                        <div class="row-2">
                            <input type="text" name="state" value="MD" maxlength="2" required>
                            <input type="text" name="zip_code" value="21252" required>
                        </div>
                    </div>
                </div>

                <div class="row-2">
                    <div>
                        <label>Emergency Contact</label>
                        <input type="text" name="emergency_name" placeholder="Full Name" required>
                    </div>
                    <div>
                        <label>Emergency Phone</label>
                        <input type="text" name="emergency_phone" placeholder="410-555-0188" required>
                    </div>
                </div>

                <button type="submit">Register Patient</button>
            </form>
        </div>

        <div class="card">
            <h2>Registered Patients (Click Name for Full History)</h2>
            <form method="GET" action="{{ url_for('patients_page') }}" class="search-bar">
                <input type="text" name="q" value="{{ search_query }}" placeholder="Search by patient name, ID, or phone...">
                <button type="submit">Search</button>
                {% if search_query %}
                <a href="{{ url_for('patients_page') }}" class="btn-clear">Clear</a>
                {% endif %}
            </form>

            <table>
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Full Name</th>
                        <th>DOB</th>
                        <th>Gender</th>
                        <th>Phone</th>
                        <th>Location</th>
                        <th>Emergency Contact</th>
                    </tr>
                </thead>
                <tbody>
                    {% if patients %}
                        {% for p in patients %}
                        <tr>
                            <td>{{ p.Patient_ID }}</td>
                            <td>
                                <a href="{{ url_for('patient_detail', patient_id=p.Patient_ID) }}" class="patient-link">
                                    {{ p.First_Name }} {{ p.Last_Name }}
                                </a>
                            </td>
                            <td>{{ p.DOB }}</td>
                            <td>{{ p.Gender }}</td>
                            <td>{{ p.Phone_Number }}</td>
                            <td>{{ p.City }}, {{ p.State }}</td>
                            <td>{{ p.Emergency_Contact_Name }} ({{ p.Emergency_Contact_Phone }})</td>
                        </tr>
                        {% endfor %}
                    {% else %}
                        <tr>
                            <td colspan="7" style="text-align:center; color:#64748b; padding:20px;">
                                No patients found matching "{{ search_query }}".
                            </td>
                        </tr>
                    {% endif %}
                </tbody>
            </table>
        </div>
    </div>
    """
    return render_page("patients", inner, patients=patients, search_query=search_query)


@app.route("/patient/<int:patient_id>")
def patient_detail(patient_id):
    conn = get_db_connection()
    patient = conn.execute("SELECT * FROM PATIENT WHERE Patient_ID = ?", (patient_id,)).fetchone()
    if not patient:
        conn.close()
        flash("Patient record not found.", "error")
        return redirect(url_for("patients_page"))

    policies = conn.execute("""
        SELECT ic.Company_Name, ic.Payer_Code, pi.Policy_Number, pi.Group_Number
        FROM PATIENT_INSURANCE pi
        JOIN INSURANCE_COMPANY ic ON pi.Insurance_ID = ic.Insurance_ID
        WHERE pi.Patient_ID = ?
    """, (patient_id,)).fetchall()

    appointments = conn.execute("""
        SELECT a.Appointment_ID, a.Appointment_Date, a.Appointment_Time, a.Status, a.Reason_For_Visit,
               r.Room_Number, GROUP_CONCAT(ms.First_Name || ' ' || ms.Last_Name || ' (' || ast.Role_In_Appointment || ')', ', ') AS Clinicians
        FROM APPOINTMENT a
        JOIN ROOM r ON a.Room_ID = r.Room_ID
        LEFT JOIN APPOINTMENT_STAFF ast ON a.Appointment_ID = ast.Appointment_ID
        LEFT JOIN MEDICAL_STAFF ms ON ast.Staff_ID = ms.Staff_ID
        WHERE a.Patient_ID = ?
        GROUP BY a.Appointment_ID
        ORDER BY a.Appointment_Date DESC
    """, (patient_id,)).fetchall()

    clinical = conn.execute("""
        SELECT a.Appointment_Date, tr.Diagnosis, tr.Visit_Notes, tr.Blood_Pressure, tr.Heart_Rate, tr.Temperature,
               pr.Medication_Name, pr.Dosage, pr.Frequency, pr.Duration
        FROM APPOINTMENT a
        JOIN TREATMENT_RECORD tr ON a.Appointment_ID = tr.Appointment_ID
        LEFT JOIN PRESCRIPTION pr ON tr.Record_ID = pr.Record_ID
        WHERE a.Patient_ID = ?
        ORDER BY a.Appointment_Date DESC
    """, (patient_id,)).fetchall()

    bills = conn.execute("""
        SELECT v.*
        FROM vw_Billing_Summary v
        JOIN BILLING_RECORD b ON v.Bill_ID = b.Bill_ID
        JOIN APPOINTMENT a ON b.Appointment_ID = a.Appointment_ID
        WHERE a.Patient_ID = ?
        ORDER BY v.Bill_ID
    """, (patient_id,)).fetchall()
    conn.close()

    inner = """
    <a href="{{ url_for('patients_page') }}" class="back-link">&larr; Back to All Patients</a>

    <div class="grid-2">
        <div class="card">
            <h2>Patient Profile: {{ patient.First_Name }} {{ patient.Last_Name }} (ID #{{ patient.Patient_ID }})</h2>
            <p><strong>Date of Birth:</strong> {{ patient.DOB }} &nbsp;|&nbsp; <strong>Gender:</strong> {{ patient.Gender }}</p>
            <p><strong>Phone:</strong> {{ patient.Phone_Number }}</p>
            <p><strong>Address:</strong> {{ patient.Street_Address }}, {{ patient.City }}, {{ patient.State }} {{ patient.Zip_Code }}</p>
            <p><strong>Emergency Contact:</strong> {{ patient.Emergency_Contact_Name }} ({{ patient.Emergency_Contact_Phone }})</p>
        </div>

        <div class="card">
            <h2>Insurance Coverage</h2>
            {% if policies %}
            <table>
                <thead>
                    <tr>
                        <th>Provider</th>
                        <th>Payer Code</th>
                        <th>Policy #</th>
                        <th>Group #</th>
                    </tr>
                </thead>
                <tbody>
                    {% for pol in policies %}
                    <tr>
                        <td>{{ pol.Company_Name }}</td>
                        <td>{{ pol.Payer_Code }}</td>
                        <td>{{ pol.Policy_Number }}</td>
                        <td>{{ pol.Group_Number or '-' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <p style="color:#64748b;">Self-Pay Patient (No active insurance policies on file).</p>
            {% endif %}
        </div>
    </div>

    <div class="card">
        <h2>Appointment History</h2>
        {% if appointments %}
        <table>
            <thead>
                <tr>
                    <th>Appt ID</th>
                    <th>Date & Time</th>
                    <th>Room</th>
                    <th>Assigned Clinicians</th>
                    <th>Reason for Visit</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {% for a in appointments %}
                <tr>
                    <td>{{ a.Appointment_ID }}</td>
                    <td>{{ a.Appointment_Date }} at {{ a.Appointment_Time }}</td>
                    <td>{{ a.Room_Number }}</td>
                    <td>{{ a.Clinicians or 'Unassigned' }}</td>
                    <td>{{ a.Reason_For_Visit }}</td>
                    <td>{{ a.Status }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% else %}
        <p style="color:#64748b;">No appointments recorded for this patient.</p>
        {% endif %}
    </div>

    <div class="card">
        <h2>Clinical Encounters, Vitals & Prescriptions</h2>
        {% if clinical %}
        <table>
            <thead>
                <tr>
                    <th>Date</th>
                    <th>Diagnosis</th>
                    <th>Vitals (BP / HR / Temp)</th>
                    <th>Notes</th>
                    <th>Medication</th>
                    <th>Dosage & Frequency</th>
                </tr>
            </thead>
            <tbody>
                {% for c in clinical %}
                <tr>
                    <td>{{ c.Appointment_Date }}</td>
                    <td><strong>{{ c.Diagnosis }}</strong></td>
                    <td>{{ c.Blood_Pressure or '-' }} | {{ c.Heart_Rate or '-' }} bpm | {{ c.Temperature or '-' }}&deg;F</td>
                    <td>{{ c.Visit_Notes or '-' }}</td>
                    <td>{{ c.Medication_Name or 'None' }}</td>
                    <td>{% if c.Medication_Name %}{{ c.Dosage }} ({{ c.Frequency }}, {{ c.Duration }}){% else %}-{% endif %}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% else %}
        <p style="color:#64748b;">No clinical treatment records on file yet.</p>
        {% endif %}
    </div>

    <div class="card">
        <h2>Billing & Payment History</h2>
        {% if bills %}
        <table>
            <thead>
                <tr>
                    <th>Bill ID</th>
                    <th>Visit Date</th>
                    <th>Total Billed</th>
                    <th>Insurance Paid</th>
                    <th>Patient Share</th>
                    <th>Paid To Date</th>
                    <th>Remaining Due</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody>
                {% for b in bills %}
                <tr>
                    <td>{{ b.Bill_ID }}</td>
                    <td>{{ b.Appointment_Date }}</td>
                    <td>${{ "%.2f"|format(b.Total_Amount) }}</td>
                    <td>${{ "%.2f"|format(b.Insurance_Covered_Amount) }}</td>
                    <td>${{ "%.2f"|format(b.Patient_Balance) }}</td>
                    <td>${{ "%.2f"|format(b.Total_Paid_To_Date) }}</td>
                    <td><strong>${{ "%.2f"|format(b.Remaining_Due) }}</strong></td>
                    <td>
                        <span class="badge {% if b.Payment_Status == 'Paid' %}badge-paid{% elif b.Payment_Status == 'Partially Paid' %}badge-partial{% else %}badge-pending{% endif %}">
                            {{ b.Payment_Status }}
                        </span>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
        {% else %}
        <p style="color:#64748b;">No billing records found for this patient.</p>
        {% endif %}
    </div>
    """
    return render_page(
        "patients",
        inner,
        patient=patient,
        policies=policies,
        appointments=appointments,
        clinical=clinical,
        bills=bills,
    )


@app.route("/appointments", methods=["GET", "POST"])
def appointments_page():
    if request.method == "POST":
        try:
            conn = get_db_connection()
            conn.execute(
                """
                INSERT INTO APPOINTMENT (Appointment_ID, Appointment_Date, Appointment_Time, Status, Reason_For_Visit, Patient_ID, Room_ID)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    int(request.form["appointment_id"]),
                    request.form["appointment_date"],
                    request.form["appointment_time"],
                    request.form["status"].strip(),
                    request.form["reason"].strip(),
                    int(request.form["patient_id"]),
                    int(request.form["room_id"]),
                ),
            )
            conn.commit()
            conn.close()
            flash("Appointment scheduled successfully!", "success")
        except sqlite3.IntegrityError as e:
            flash(f"Database Integrity Error (Blocked Invalid Input): {e}", "error")
        except Exception as e:
            flash(f"Error: {e}", "error")
        return redirect(url_for("appointments_page"))

    conn = get_db_connection()
    patients = conn.execute("SELECT Patient_ID, First_Name, Last_Name FROM PATIENT ORDER BY Patient_ID").fetchall()
    rooms = conn.execute("SELECT Room_ID, Room_Number, Room_Type FROM ROOM ORDER BY Room_ID").fetchall()
    appointments = conn.execute("""
        SELECT a.Appointment_ID, a.Appointment_Date, a.Appointment_Time, a.Status, a.Reason_For_Visit,
               a.Patient_ID, p.First_Name || ' ' || p.Last_Name AS Patient_Name, r.Room_Number
        FROM APPOINTMENT a
        JOIN PATIENT p ON a.Patient_ID = p.Patient_ID
        JOIN ROOM r ON a.Room_ID = r.Room_ID
        ORDER BY a.Appointment_Date DESC, a.Appointment_Time DESC
    """).fetchall()
    conn.close()

    inner = """
    <div class="split-grid">
        <div class="card">
            <h2>Schedule New Appointment</h2>
            <form method="POST">
                <label>Appointment ID</label>
                <input type="number" name="appointment_id" placeholder="e.g., 3007" required>

                <label>Patient</label>
                <select name="patient_id" required>
                    {% for p in patients %}
                    <option value="{{ p.Patient_ID }}">{{ p.Patient_ID }} - {{ p.First_Name }} {{ p.Last_Name }}</option>
                    {% endfor %}
                </select>

                <label>Exam Room</label>
                <select name="room_id" required>
                    {% for r in rooms %}
                    <option value="{{ r.Room_ID }}">{{ r.Room_Number }} ({{ r.Room_Type }})</option>
                    {% endfor %}
                </select>

                <label>Date & Time</label>
                <div class="row-2">
                    <input type="date" name="appointment_date" required>
                    <input type="time" name="appointment_time" required>
                </div>

                <label>Status</label>
                <input type="text" name="status" value="Scheduled" required>

                <label>Reason for Visit</label>
                <input type="text" name="reason" placeholder="e.g., Follow-up consultation" required>

                <button type="submit">Book Appointment</button>
            </form>
        </div>

        <div class="card">
            <h2>Scheduled & Completed Appointments</h2>
            <table>
                <thead>
                    <tr>
                        <th>Appt ID</th>
                        <th>Date</th>
                        <th>Time</th>
                        <th>Patient</th>
                        <th>Room</th>
                        <th>Reason</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for a in appointments %}
                    <tr>
                        <td>{{ a.Appointment_ID }}</td>
                        <td>{{ a.Appointment_Date }}</td>
                        <td>{{ a.Appointment_Time }}</td>
                        <td>
                            <a href="{{ url_for('patient_detail', patient_id=a.Patient_ID) }}" class="patient-link">
                                {{ a.Patient_Name }}
                            </a>
                        </td>
                        <td>{{ a.Room_Number }}</td>
                        <td>{{ a.Reason_For_Visit }}</td>
                        <td>{{ a.Status }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
    """
    return render_page("appointments", inner, patients=patients, rooms=rooms, appointments=appointments)


@app.route("/billing", methods=["GET", "POST"])
def billing_page():
    if request.method == "POST":
        try:
            conn = get_db_connection()
            bill_id = int(request.form["bill_id"])
            amount = float(request.form["amount_paid"])

            bill_info = conn.execute(
                "SELECT Remaining_Due, Patient_Balance FROM vw_Billing_Summary WHERE Bill_ID = ?",
                (bill_id,),
            ).fetchone()

            if bill_info and amount > round(bill_info["Remaining_Due"], 2):
                conn.close()
                flash(f"Validation Error: Payment (${amount:.2f}) exceeds remaining balance (${bill_info['Remaining_Due']:.2f}).", "error")
                return redirect(url_for("billing_page"))

            conn.execute(
                """
                INSERT INTO PAYMENT (Payment_ID, Payment_Date, Amount_Paid, Payment_Method, Bill_ID)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    int(request.form["payment_id"]),
                    request.form["payment_date"],
                    amount,
                    request.form["payment_method"],
                    bill_id,
                ),
            )

            updated = conn.execute(
                "SELECT Remaining_Due, Total_Paid_To_Date FROM vw_Billing_Summary WHERE Bill_ID = ?",
                (bill_id,),
            ).fetchone()

            if updated["Remaining_Due"] <= 0:
                new_status = "Paid"
            elif updated["Total_Paid_To_Date"] > 0:
                new_status = "Partially Paid"
            else:
                new_status = "Pending"

            conn.execute(
                "UPDATE BILLING_RECORD SET Payment_Status = ? WHERE Bill_ID = ?",
                (new_status, bill_id),
            )
            conn.commit()
            conn.close()
            flash(f"Payment recorded and Bill #{bill_id} status updated to '{new_status}'!", "success")
        except sqlite3.IntegrityError as e:
            flash(f"Database Constraint Error (Blocked Invalid Input): {e}", "error")
        except Exception as e:
            flash(f"Error: {e}", "error")
        return redirect(url_for("billing_page"))

    conn = get_db_connection()
    bills = conn.execute("SELECT * FROM vw_Billing_Summary ORDER BY Bill_ID").fetchall()
    conn.close()

    inner = """
    <div class="split-grid">
        <div class="card">
            <h2>Record Patient Payment</h2>
            <form method="POST">
                <label>Payment ID</label>
                <input type="number" name="payment_id" placeholder="e.g., 7007" required>

                <label>Billing Record</label>
                <select name="bill_id" required>
                    {% for b in bills %}
                    <option value="{{ b.Bill_ID }}">Bill #{{ b.Bill_ID }} — {{ b.Patient_Name }} (Due: ${{ "%.2f"|format(b.Remaining_Due) }})</option>
                    {% endfor %}
                </select>

                <label>Payment Amount ($)</label>
                <input type="number" step="0.01" name="amount_paid" placeholder="e.g., 15.00" required>

                <label>Payment Method</label>
                <select name="payment_method" required>
                    <option value="Credit Card">Credit Card</option>
                    <option value="Debit Card">Debit Card</option>
                    <option value="Cash">Cash</option>
                    <option value="Check">Check</option>
                </select>

                <label>Payment Date</label>
                <input type="date" name="payment_date" value="2026-12-05" required>

                <button type="submit">Submit Payment</button>
            </form>
        </div>

        <div class="card">
            <h2>Billing & Installment Summary</h2>
            <table>
                <thead>
                    <tr>
                        <th>Bill ID</th>
                        <th>Patient Name</th>
                        <th>Visit Date</th>
                        <th>Total Billed</th>
                        <th>Insurance</th>
                        <th>Patient Share</th>
                        <th>Paid</th>
                        <th>Due</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for b in bills %}
                    <tr>
                        <td>{{ b.Bill_ID }}</td>
                        <td>{{ b.Patient_Name }}</td>
                        <td>{{ b.Appointment_Date }}</td>
                        <td>${{ "%.2f"|format(b.Total_Amount) }}</td>
                        <td>${{ "%.2f"|format(b.Insurance_Covered_Amount) }}</td>
                        <td>${{ "%.2f"|format(b.Patient_Balance) }}</td>
                        <td>${{ "%.2f"|format(b.Total_Paid_To_Date) }}</td>
                        <td><strong>${{ "%.2f"|format(b.Remaining_Due) }}</strong></td>
                        <td>
                            <span class="badge {% if b.Payment_Status == 'Paid' %}badge-paid{% elif b.Payment_Status == 'Partially Paid' %}badge-partial{% else %}badge-pending{% endif %}">
                                {{ b.Payment_Status }}
                            </span>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
    """
    return render_page("billing", inner, bills=bills)


@app.route("/clinical")
def clinical_page():
    conn = get_db_connection()
    clinical = conn.execute("SELECT * FROM vw_Patient_Clinical_Summary ORDER BY Appointment_Date DESC").fetchall()
    conn.close()

    inner = """
    <div class="card">
        <h2>Clinical & Prescription History</h2>
        <table>
            <thead>
                <tr>
                    <th>Patient</th>
                    <th>Visit Date</th>
                    <th>Diagnosis</th>
                    <th>Medication</th>
                    <th>Dosage</th>
                    <th>Frequency</th>
                </tr>
            </thead>
            <tbody>
                {% for c in clinical %}
                <tr>
                    <td>
                        <a href="{{ url_for('patient_detail', patient_id=c.Patient_ID) }}" class="patient-link">
                            {{ c.Patient_Name }}
                        </a>
                    </td>
                    <td>{{ c.Appointment_Date }}</td>
                    <td>{{ c.Diagnosis }}</td>
                    <td>{{ c.Medication_Name or 'None' }}</td>
                    <td>{{ c.Dosage or '-' }}</td>
                    <td>{{ c.Frequency or '-' }}</td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
    """
    return render_page("clinical", inner, clinical=clinical)
