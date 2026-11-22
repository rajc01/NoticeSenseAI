"""
=============================================================================
Module: src/generate_datasets.py
Project: NoticeSenseAI
Description: Generates the structured Original Dataset (50 records) and
             triggers live/cached API data collection for the 5 universities.
=============================================================================
"""

import os
import sys
sys.path.insert(0, os.path.abspath("."))

import pandas as pd
from src.api_collection import APIDataCollector


def generate_original_dataset(dates_pool=None):
    """
    Generates 50 rich, academic circular records reflecting SNDT Women's University
    and partner higher education institutions in Mumbai.
    """
    institutions = [
        ("SNDT Women's University, Mumbai", "SNDT Juhu Campus, Santacruz West, Mumbai", "sndt.ac.in"),
        ("University of Mumbai, Mumbai", "Vidyanagari Kalina Campus, Mumbai", "mu.ac.in"),
        ("IIT Bombay, Mumbai", "IIT Bombay Powai Campus, Mumbai", "iitb.ac.in"),
        ("VJTI, Mumbai", "VJTI Matunga Campus, Mumbai", "vjti.ac.in"),
        ("NMIMS, Mumbai", "NMIMS Vile Parle Campus, Mumbai", "nmims.edu")
    ]

    departments = [
        "Computer Science & IT",
        "Postgraduate Admissions Directorate",
        "Examination & Evaluation Division",
        "Placement & Industry Relations Cell",
        "Student Welfare & Scholarship Cell",
        "School of Technology Management",
        "Electrical & Electronics Engineering",
        "Department of Commerce & Finance",
        "Academic Registrar Office",
        "Hostel & Campus Administration"
    ]

    categories = [
        "Admission",
        "Examination",
        "Fee Payment",
        "Interview Schedule",
        "Scholarship",
        "Document Verification"
    ]

    records = []
    if not dates_pool:
        dates_pool = ["2026-08-31", "2026-09-01", "2026-09-02", "2026-09-03", "2026-09-04", "2026-09-05", "2026-09-06"]
    issue_dates_pool = ["2026-08-15", "2026-08-18", "2026-08-20", "2026-08-22", "2026-08-25"]

    for i in range(1, 51):
        inst, venue, domain = institutions[(i - 1) % len(institutions)]
        dept = departments[(i - 1) % len(departments)]
        cat = categories[(i - 1) % len(categories)]
        
        deadline = dates_pool[(i - 1) % len(dates_pool)]
        issue_date = issue_dates_pool[(i - 1) % len(issue_dates_pool)]
        
        if cat == "Admission":
            rnd = ((i % 3) + 1)
            title = f"MCA / PG Degree Admission 2026 - Round {rnd} Reporting & Verification"
            req_docs = "10th & 12th Marksheet, Graduation Degree/Provisional, CET Scorecard, Domicile Certificate, Caste Validity (if applicable), Aadhaar Card"
            fee = 45000 + ((i % 5) * 15000)
            target = "PG / MCA First Year Enrolled Candidates"
            desc = f"Candidates allotted seats under CAP Round {rnd} must report in person at {venue} with all original certificates and seat acceptance fee before {deadline}."
        elif cat == "Examination":
            title = f"End-Semester Examination Schedule & Hall Ticket Issuance - Term 2026"
            req_docs = "College Identity Card, Examination Form Copy, Fee Clearance Receipt"
            fee = 1200 + ((i % 4) * 300)
            target = "Registered Semester Students"
            desc = f"Eligible students must download exam hall tickets from university portal and clear pending examination dues before the cut-off date {deadline}."
        elif cat == "Fee Payment":
            title = f"Academic Tuition & Laboratory Fee Installment Notice (Term II)"
            req_docs = "Online Payment Challan Copy, Previous Fee Receipt, Student ID"
            fee = 35000 + ((i % 6) * 12000)
            target = "All Continuing Regular Students"
            desc = f"Notice is hereby given for payment of Semester II tuition and laboratory fees. Late fee surcharge of INR 500 will apply past {deadline}."
        elif cat == "Interview Schedule":
            title = f"Ph.D. & Postgraduate Fellowship Interview Schedule 2026"
            req_docs = "Research Proposal Copy, Statement of Purpose (SOP), Master Degree Marksheets, GATE/NET Scorecard, Valid Photo ID"
            fee = 500
            target = "Shortlisted Ph.D. / PG Research Applicants"
            desc = f"Shortlisted applicants are required to attend the viva-voce and interview panel in person at {venue} on the designated date {deadline} sharp at 09:30 AM."
        elif cat == "Scholarship":
            title = f"Merit-cum-Means Post-Matric State Scholarship Application & Renewal"
            req_docs = "Income Certificate (Tahsildar issued), Caste Certificate, Ration Card, Bank Account Passbook (Aadhaar linked), Marksheets"
            fee = 0
            target = "Eligible Reserved & EWS Category Students"
            desc = f"Eligible students seeking fee reimbursement or scholarship renewal must upload and physically verify requisite documentation at Student Welfare Office before {deadline}."
        else:  # Document Verification
            title = f"Mandatory Document Verification & Eligibility Clearance Circular"
            req_docs = "Migration Certificate, Transfer Certificate (TC), Anti-Ragging Affidavit, Medical Fitness Certificate"
            fee = 300
            target = "Newly Admitted Academic Year 2026-27 Candidates"
            desc = f"All freshly admitted candidates must complete physical verification of original eligibility documents at the administrative registrar block by {deadline}."

        clean_inst_code = inst.split()[0].replace("'", "").replace(".", "").upper()
        nid = f"NOT_{clean_inst_code}_{i:03d}"
        clean_cat = cat.lower().replace(" ", "_")
        email = f"registrar@{domain}" if i % 2 == 0 else f"helpdesk.{clean_cat}@{domain}"

        records.append({
            "Notice_ID": nid,
            "Institution_Name": inst,
            "Department": dept,
            "Notice_Title": title,
            "Category": cat,
            "Issue_Date": issue_date,
            "Deadline_Date": deadline,
            "Target_Audience": target,
            "Venue_Location": venue,
            "Required_Documents": req_docs,
            "Fee_Amount_INR": fee,
            "Contact_Email": email,
            "Notice_Description": desc
        })

    df_orig = pd.DataFrame(records)
    os.makedirs("data", exist_ok=True)
    out_path = os.path.join("data", "original_dataset.csv")
    df_orig.to_csv(out_path, index=False)
    print(f"[Success] Original dataset created at '{out_path}' with {len(df_orig)} records and {len(df_orig.columns)} columns.")
    return df_orig


def main():
    print("=" * 60)
    print("NoticeSenseAI Data Generation & API Collection Engine")
    print("=" * 60)
    
    # 1. Collect API Data for the 5 Universities (7 days)
    print("\n[Step 1] Collecting API Dataset across 5 APIs...")
    collector = APIDataCollector()
    locations = [
        "SNDT Women's University, Mumbai",
        "University of Mumbai, Mumbai",
        "IIT Bombay, Mumbai",
        "VJTI, Mumbai",
        "NMIMS, Mumbai"
    ]
    df_api = collector.collect_dataset_for_locations(locations)
    api_path = os.path.join("data", "api_dataset.csv")
    df_api.to_csv(api_path, index=False)
    print(f"[Success] API dataset created at '{api_path}' with {len(df_api)} records and {len(df_api.columns)} columns.")

    # 2. Generate Original Academic Notices Dataset matching the exact API temporal window
    api_dates = sorted(df_api["Date"].unique().tolist())
    df_orig = generate_original_dataset(dates_pool=api_dates)
    print(f"[Success] Original dataset aligned with {len(api_dates)} API dates.")


if __name__ == "__main__":
    main()
