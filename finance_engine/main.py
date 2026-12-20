from policy_engine import run_policy_engine

# ==========================================
# FINFLOW AI - MAIN PROGRAM
# ==========================================

def main():

    request = {

        # P01 - Budget
        "allocated": 200000,
        "spent": 50000,
        "reserved": 20000,
        "amount": 30000,

        # P02 - Vendor
        "vendor_id": "V001",
        "vendors": {
            "V001": {
                "name": "ABC Technologies",
                "verified": True,
                "active": True
            }
        },

        # P03 - Quotations
        "quotations": [
            "quote1.pdf",
            "quote2.pdf"
        ],

        # P05 and P06 - Purchase Requests
        "requests": [
            {
                "id": "R001",
                "employee": "EMP101",
                "vendor": "V001",
                "category": "Equipment",
                "amount": 30000,
                "date": "2026-12-01"
            },
            {
                "id": "R002",
                "employee": "EMP102",
                "vendor": "V002",
                "category": "Furniture",
                "amount": 15000,
                "date": "2026-12-03"
            }
        ],

        # P07 - Employee Limit
        "employee": "EMP101",
        "purchase_limit": 50000,

        # P08 - Department
        "department": "IT",
        "allowed_department": "IT",

        # P09 - Employee Status
        "status": "ACTIVE"

        # Add P10 required fields here
    }

    print("\nWELCOME TO FINFLOW AI")

    run_policy_engine(request)


if __name__ == "__main__":
    main()