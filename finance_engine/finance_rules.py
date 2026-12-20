# FINFLOW AI
# P01 - BUDGET VALIDATION

def check_budget(allocated, spent, reserved, purchase_amount):

    available_budget = allocated - spent - reserved

    print("\n----- BUDGET VALIDATION -----")
    print("Allocated Budget: ₹", allocated)
    print("Already Spent: ₹", spent)
    print("Reserved Budget: ₹", reserved)
    print("Available Budget: ₹", available_budget)
    print("Purchase Amount: ₹", purchase_amount)

    if purchase_amount <= 0:
        print("RESULT: FAIL")
        print("Reason: Invalid purchase amount")

    elif purchase_amount <= available_budget:
        print("RESULT: PASS")
        print("Reason: Sufficient budget available")

    else:
        print("RESULT: FAIL")
        print("Reason: Insufficient budget")


# SAMPLE TEST

check_budget(
    allocated=200000,
    spent=50000,
    reserved=20000,
    purchase_amount=150000
)

# =================================
# P02 - VENDOR VERIFICATION
# =================================

def check_vendor(vendor_id, vendors):

    print("\n----- VENDOR VERIFICATION -----")

    if vendor_id not in vendors:
        print("RESULT: FAIL")
        print("Reason: Vendor is not registered")
        return

    vendor = vendors[vendor_id]

    if vendor["verified"] == False:
        print("RESULT: FAIL")
        print("Reason: Vendor is not verified")
        return

    if vendor["active"] == False:
        print("RESULT: FAIL")
        print("Reason: Vendor is inactive")
        return

    print("RESULT: PASS")
    print("Reason: Vendor verified successfully")


# SAMPLE VENDOR DATABASE

vendors = {
    "V001": {
        "name": "ABC Technologies",
        "verified": True,
        "active": True
    },

    "V002": {
        "name": "XYZ Suppliers",
        "verified": False,
        "active": True
    },

    "V003": {
        "name": "Tech Solutions",
        "verified": True,
        "active": False
    }
}


# TEST VENDOR

check_vendor("V999", vendors)
# =================================
# P03 - QUOTATION VALIDATION
# =================================

def check_quotations(purchase_amount, quotations):

    print("\n----- QUOTATION VALIDATION -----")

    # Determine required quotations

    if purchase_amount <= 10000:
        required = 1

    elif purchase_amount <= 50000:
        required = 2

    else:
        required = 3

    # Count submitted quotations

    submitted = len(quotations)

    print("Purchase Amount: ₹", purchase_amount)
    print("Required Quotations:", required)
    print("Submitted Quotations:", submitted)

    # Validate quotations

    if purchase_amount <= 0:
        print("RESULT: FAIL")
        print("Reason: Invalid purchase amount")

    elif submitted >= required:
        print("RESULT: PASS")
        print("Reason: Required quotations provided")

    else:
        print("RESULT: FAIL")
        print("Reason: Insufficient quotations")


# =================================
# TEST CASES
# =================================

# Test 1: ₹8,000 purchase with 1 quotation

check_quotations(
    purchase_amount=8000,
    quotations=["quote1.pdf"]
)

# Test 2: ₹30,000 purchase with 2 quotations

check_quotations(
    purchase_amount=30000,
    quotations=["quote1.pdf", "quote2.pdf"]
)

# Test 3: ₹80,000 purchase with 2 quotations

check_quotations(
    purchase_amount=80000,
    quotations=["quote1.pdf", "quote2.pdf"]
)
# =================================
# P04 - APPROVAL HIERARCHY
# =================================

def check_approval(purchase_amount, approved_by=None):

    print("\n----- APPROVAL HIERARCHY -----")

    if purchase_amount <= 0:
        print("RESULT: FAIL")
        print("Reason: Invalid purchase amount")
        return

    if purchase_amount <= 10000:
        required_approver = "Department Manager"

    elif purchase_amount <= 50000:
        required_approver = "Finance Manager"

    elif purchase_amount <= 200000:
        required_approver = "Finance Head"

    else:
        required_approver = "CFO"

    print("Purchase Amount: ₹", purchase_amount)
    print("Required Approver:", required_approver)

    if approved_by == required_approver:
        print("RESULT: PASS")
        print("Purchase approved successfully")

    else:
        print("RESULT: PENDING")
        print("Waiting for approval from:", required_approver)


# =================================
# TEST CASES
# =================================

check_approval(8000)

check_approval(30000)

check_approval(80000)

check_approval(250000)

check_approval(80000, "Finance Head")
# ==========================================
# P05 - PURCHASE SPLITTING DETECTION
# ==========================================

from datetime import date


def detect_purchase_splitting(requests, threshold=50000):

    print("\n----- PURCHASE SPLITTING DETECTION -----")

    flagged_groups = []

    # Group requests by employee, vendor and category
    groups = {}

    for request in requests:

        key = (
            request["employee"],
            request["vendor"],
            request["category"]
        )

        groups.setdefault(key, []).append(request)

    # Check purchases within 7 days

    for key, group_requests in groups.items():

        group_requests.sort(
            key=lambda x: date.fromisoformat(x["date"])
        )

        for i in range(len(group_requests)):

            window_requests = []

            start_date = date.fromisoformat(
                group_requests[i]["date"]
            )

            for request in group_requests[i:]:

                current_date = date.fromisoformat(
                    request["date"]
                )

                days = (current_date - start_date).days

                if days <= 7:
                    window_requests.append(request)

            total_amount = sum(
                r["amount"] for r in window_requests
            )

            # Check if multiple small requests cross threshold

            if (
                len(window_requests) > 1
                and total_amount > threshold
                and all(
                    r["amount"] <= threshold
                    for r in window_requests
                )
            ):

                request_ids = tuple(
                    r["id"] for r in window_requests
                )

                if request_ids not in flagged_groups:

                    flagged_groups.append(request_ids)

                    print("\nWARNING: Possible purchase splitting!")
                    print("Employee:", key[0])
                    print("Vendor:", key[1])
                    print("Category:", key[2])
                    print("Number of requests:", len(window_requests))
                    print("Combined amount: ₹", total_amount)

                    print("Request IDs:", request_ids)

    if flagged_groups:

        print("\nRESULT: FLAGGED")
        print("Reason: Multiple purchases crossed the threshold.")

    else:

        print("\nRESULT: PASS")
        print("No purchase splitting detected.")

    return flagged_groups


# ==========================================
# SAMPLE TEST DATA
# ==========================================

purchase_requests = [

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
        "employee": "EMP101",
        "vendor": "V001",
        "category": "Equipment",
        "amount": 30000,
        "date": "2026-12-03"
    },

    {
        "id": "R003",
        "employee": "EMP101",
        "vendor": "V001",
        "category": "Equipment",
        "amount": 30000,
        "date": "2026-12-05"
    }
]


# RUN TEST

detect_purchase_splitting(purchase_requests)

# RUN TEST

detect_purchase_splitting(purchase_requests)
# ==========================================
# P06 - DUPLICATE PURCHASE DETECTION
# ==========================================

def check_duplicate(requests):

    print("\n----- DUPLICATE PURCHASE DETECTION -----")

    seen_requests = {}
    duplicates = []

    for request in requests:

        # Create a unique comparison key
        key = (
            request["employee"],
            request["vendor"],
            request["amount"],
            request["category"]
        )

        if key in seen_requests:

            print("\nWARNING: Duplicate purchase detected!")

            print("Original Request:", seen_requests[key])
            print("Duplicate Request:", request["id"])

            duplicates.append(request["id"])

        else:

            seen_requests[key] = request["id"]

    if duplicates:

        print("\nRESULT: FAIL")
        print("Reason: Duplicate purchase requests found")

    else:

        print("\nRESULT: PASS")
        print("Reason: No duplicate purchases found")

    return duplicates


# ==========================================
# SAMPLE TEST DATA
# ==========================================

duplicate_requests = [

    {
        "id": "R101",
        "employee": "EMP101",
        "vendor": "V001",
        "amount": 20000,
        "category": "Equipment"
    },

    {
        "id": "R102",
        "employee": "EMP101",
        "vendor": "V001",
        "amount": 20000,
        "category": "Equipment"
    },

    {
        "id": "R103",
        "employee": "EMP102",
        "vendor": "V002",
        "amount": 30000,
        "category": "Furniture"
    }
]


# RUN P06 TEST

check_duplicate(duplicate_requests)
# ==========================================
# P07 - EMPLOYEE PURCHASE LIMIT VALIDATION
# ==========================================

def check_employee_limit(request):

    print("\n----- EMPLOYEE PURCHASE LIMIT CHECK -----")

    employee = request["employee"]
    amount = request["amount"]
    limit = request["purchase_limit"]

    print("Employee:", employee)
    print("Purchase Amount:", amount)
    print("Allowed Limit:", limit)

    if amount <= limit:

        print("\nRESULT: PASS")
        print("Reason: Purchase is within employee limit")
        return True

    else:

        print("\nRESULT: FAIL")
        print("Reason: Purchase exceeds employee limit")
        return False


# ==========================================
# SAMPLE TEST DATA
# ==========================================

employee_request = {
    "employee": "EMP101",
    "amount": 25000,
    "purchase_limit": 30000
}


# RUN P07 TEST

check_employee_limit(employee_request)
# ==========================================
# P08 - EMPLOYEE DEPARTMENT VALIDATION
# ==========================================

def check_employee_department(request):

    print("\n----- EMPLOYEE DEPARTMENT VALIDATION -----")

    employee = request["employee"]
    department = request["department"]
    allowed_department = request["allowed_department"]

    print("Employee:", employee)
    print("Employee Department:", department)
    print("Allowed Department:", allowed_department)

    if department == allowed_department:

        print("\nRESULT: PASS")
        print("Reason: Employee belongs to allowed department")
        return True

    else:

        print("\nRESULT: FAIL")
        print("Reason: Employee does not belong to allowed department")
        return False


# ==========================================
# SAMPLE TEST DATA
# ==========================================

employee_request = {
    "employee": "EMP101",
    "department": "IT",
    "allowed_department": "IT"
}


# RUN P08 TEST

check_employee_department(employee_request)
# ==========================================
# P09 - EMPLOYEE ACTIVE STATUS VALIDATION
# ==========================================

def check_employee_status(request):

    print("\n----- EMPLOYEE ACTIVE STATUS CHECK -----")

    employee = request["employee"]
    status = request["status"]

    print("Employee:", employee)
    print("Employee Status:", status)

    if status == "ACTIVE":

        print("\nRESULT: PASS")
        print("Reason: Employee is active")
        return True

    else:

        print("\nRESULT: FAIL")
        print("Reason: Employee is inactive")
        return False


# ==========================================
# SAMPLE TEST DATA
# ==========================================

employee_request = {
    "employee": "EMP101",
    "status": "ACTIVE"
}


# RUN P09 TEST

check_employee_status(employee_request)
# ==========================================
# P10 - EMPLOYEE ID VALIDATION
# ==========================================

def check_employee_id(request):

    print("\n----- EMPLOYEE ID VALIDATION -----")

    employee = request["employee"]
    employee_id = request["employee_id"]

    print("Employee:", employee)
    print("Employee ID:", employee_id)

    if employee_id.startswith("EMP") and len(employee_id) == 6:

        print("\nRESULT: PASS")
        print("Reason: Employee ID is valid")
        return True

    else:

        print("\nRESULT: FAIL")
        print("Reason: Employee ID is invalid")
        return False


# ==========================================
# SAMPLE TEST DATA
# ==========================================

employee_request = {
    "employee": "Prajwal",
    "employee_id": "EMP101"
}


# RUN P10 TEST

check_employee_id(employee_request)