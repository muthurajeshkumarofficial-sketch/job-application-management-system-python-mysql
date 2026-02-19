# Job Application Management System (Python + PyMySQL + MySQL + Pandas)

A console-based Job Application Management System developed using Python and MySQL with PyMySQL integration. This project implements complete CRUD (Create, Read, Update, Delete) operations with separate Client and Server modules and includes reporting features using Pandas.

This system simulates a real-world job portal workflow where applicants apply for job roles and administrators manage applications and generate analytical reports.

---

## Key Features

### Client Module (Applicant Side)

Applicants can perform the following actions:

- Apply for a job role
- Enter personal details (Name, Email, Role)
- View their application status

Application status includes:

- Selected
- Rejected
- On Hold
- Pending

Restrictions:

- Cannot modify records
- Cannot delete records
- Cannot view other applicants' data

---

### Server Module (Admin Side)

Admin has full CRUD access.

Admin can:

Create:
- Add new applicant manually

Read:
- View all applicants
- View specific applicant by ID

Update:
- Update applicant details
- Update application status

Delete:
- Delete applicant record

---

### Reporting Module (Using Pandas)

This module generates analytical reports using database data.

Reports include:

#### Monthly Application Report
Shows total applications per month.

#### Status Summary Report
Shows count of each status using value_counts()

Example output:

Selected    10  
Rejected     5  
On Hold      3  
Pending      8  

#### Role Summary Report

Example output:

Data Analyst         12  
Machine Learning      7  
Software Engineer    15  

---

## Technologies Used

- Python 3.x
- MySQL
- PyMySQL
- Pandas

---

## Project Structure

