Healthcare Center Database Management System
Team: Team 4

Project Overview:

The Healthcare Centre Database Management System is a relational database which has been designed to improve the way in which the healthcare information of Towson Community Healthcare Centre is managed. It is a system which brings together all the patient records, appointments, medical staff information, treatment records, prescriptions, billing, insurance and payments into a single database. The system was built using SQLite and implemented via DB Browser for SQLite with a web portal developed using Python Flask.

Business Problem:

Healthcare organisations hold massive amounts of data (patient data, staff data, appointments, prescriptions, billing, insurance etc). If you're managing that data manually you're going to end up with duplicates, data quality issues and a whole host of operational inefficiencies.

The aim of this project is to build a secure and well-structured database management system which will improve accuracy, ensure data integrity and enable the delivery of meaningful business reporting and analysis to support the operation of the business.

Database Technology

Database Management System: SQLite

SQLite was selected because it:

- Provides strict schema enforcement for healthcare data
- Supports relational database design principles
- Is lightweight and efficient
- Offers an easy-to-use interface through DB Browser for SQLite
- Allows rapid development and testing of SQL queries and constraints

Project Scope

The database supports four major workflows:

 Clinical Workflow
- Patient registration
- Appointment scheduling
- Staff assignment
- Treatment documentation
- Prescription management

Insurance Workflow:
- Management of insurance providers
- Multiple insurance policies per patient
- Policy tracking

Staff Workflow:
- Department assignment
- Appointment participation tracking

 Financial Workflow:
- Billing generation
- Payment tracking
- Outstanding balance reporting

 Database Structure

 Main Tables:

1. Department
2. Room
3. Medical_Staff
4. Patient
5. Insurance_Company
6. Patient_Insurance
7. Appointment
8. Appointment_Staff
9. Treatment_Record
10. Prescription
11. Billing_Record
12. Payment

The database uses primary keys, foreign keys, composite keys and relationship tables to ensure data integrity and to support many to many relationships.

 Business Rules

Key business rules implemented include:

- Every patient has a unique Patient ID.
- Each member of the medical staff is in one department.
- Department names must be unique.
- All appointments must be linked to a patient.
- The treatment records must be linked to the appointments.
- Prescriptions must be linked to the treatment records.
- Billing records must be linked to appointments.
- A patient may have more than one insurance policy.
- A number of staff can be on the same appointment.

Normalization

The database was normalized to Third Normal Form (3NF):

- All attributes are atomic (1NF).
- Non-key attributes are a function of the entire primary key (2NF).
- Transitive dependencies removed (3NF).

This structure minimises redundancy whilst maintaining data integrity.

Integrity Constraints

 Entity Integrity:

- Each table has a primary key.
- Primary keys are unique and can't be NULL.
- Use composite keys where appropriate.

 Referential Integrity:

- Foreign keys reference valid parent records.
- A patient must exist prior to an appointment being created.
- Departments must exist prior to rooms and staff being assigned.
- Treatment records, prescriptions, billing records and payments all require valid parent records.

 Domain Constraints:

- Approved medical staff positions are mandated.
- Patient gender values are restricted to valid entries.
- The appointment statuses are all in the standard categories.
- Payment and room capacity values must be positive.
- Billing amounts cannot be negative.

Sample Business Queries

The database supports analytical and operational reporting through SQL queries, including:

1. Department appointment and revenue analysis
2. Patient installment payment tracking
3. Patients with completed appointments and active prescriptions
4. Emergency contact directory generation
5. Clinical summary reporting
6. Outstanding balance reporting
7. Staff appointment participation counts
8. Multiple insurance policy identification
9. Average patient vital sign analysis
10. Prescription and provider reporting

Website Implementation

A web portal was built using Python Flask and was directly connected to the SQLite database.

 Features:

- Dashboard metrics: Displays real-time summary metrics (registered patients, total appointments, open/unpaid bills, and total outstanding patient balance) with quick-access navigation.

- Patient registration and directory management: Supports registering new patients (`INSERT`), searching by patient name, ID, or phone number, and viewing full multi-table patient profiles (demographics, insurance policies, appointments, vitals/diagnoses, prescriptions, and billing history).

- Appointment scheduling: Schedules new clinic appointments (`INSERT`) with room/patient assignments and displays upcoming and completed visits.

- Billing and payment tracking: Logs installment payments (`INSERT`), validates that payments do not exceed `Remaining_Due`, and automatically updates `BILLING_RECORD.Payment_Status` (`Paid`, `Partially Paid`, or `Pending`) while pulling live totals from `vw_Billing_Summary`.

- Clinical records management: Retrieves patient diagnoses and prescription histories from `vw_Patient_Clinical_Summary`.

- CRUD database operations: Enforces `PRAGMA foreign_keys = ON`, `UNIQUE` constraints (blocking duplicate SSNs), and `CHECK` constraints (blocking non-positive payment amounts or invalid appointment statuses) with user-facing error banners.

Live Website URL:

https://aamankw7.pythonanywhere.com/

Hosting Environment:

Hosted exclusively on PythonAnywhere (`flask_app.py` connected directly to `/home/aamankw7/mysite/tchc_database.db` via Python's built-in `sqlite3` module).

Tech Stack:

Python 3, Flask, SQLite3, HTML5/CSS3




AI Tool Disclosure

AI assistance (Gemini) was used to assist with the Flask routing and interface development. All the CRUD operations and SQLite constraints have been tested and validated.

Verification 
All generated routes, SQL queries, and forms were verified by our team through end-to-end testing on the live PythonAnywhere deployment against tchc_database.db confirming accurate record creation/updates and verifying that invalid inputs (such as duplicate SSNs, negative payments, and overpayments) are properly blocked by SQLite constraints.

Installation and Setup

 Requirements

- DB Browser for SQLite
- SQLite
- Python 3.x
- Flask

Steps

1. Clone the repository.
2. Open the SQLite database file using DB Browser for SQLite.
3. Run the schema script to create all the tables.
4. Run the sample data script to populate the database.
5. Check that the queries run successfully.
6. Launch the Flask application:

bash
python flask_app.py

7. Open up the local web server in your browser.

Repository Contents

- README.md
- proj_cre.sql
- proj_ins.sql
- proj_qeu.sql
- tchc_database.db
- flask_app.py
- ER diagram documentation
- Healthcare Database D3 presentation.pptx

Team Contributions

Amanda Amankwah - https://github.com/amandakua
- ER Model
- Database creation
- Website creation
- GitHub repository creation
- PowerPoint sections: Project Scope, Relationships, Functional Dependencies, 3NF, Validation Check, Database Update Check

Faustina Mensah- https://github.com/fmensah2
- Business Problem presentation section
- Collection Overview section
- ER Model contribution
- Mission Statement (D1)
- SQL Queries 9–10
- Website tester
- README creation

Khya Gillum
- ER Model contribution
- Database creation
- Conceptual Schema (D1)
- SQL Queries 5–8

Conclusion

The Healthcare Centre Database Management System is a very good example of how a well-designed relational database can be used to manage the day to day running of a healthcare centre. It brings together patient management, clinical records, billing, insurance and reporting into one system and is a clear demonstration of the benefits of using a database in this type of environment. It leads to greater accuracy, greater consistency and better decision making.
