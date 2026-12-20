from finance_rules import (
    check_budget,
    check_vendor,
    check_quotations,
    check_approval,
    detect_purchase_splitting,
    check_duplicate,
    check_employee_limit,
    check_employee_department,
    check_employee_status,
    check_employee_id
)


def run_policy_engine(request):

    print("\n========== FINFLOW AI ==========")
    print("RUNNING FINANCE POLICIES")

    print("\n1. Budget Validation")
    check_budget(
        request["allocated"],
        request["spent"],
        request["reserved"],
        request["amount"]
    )

    print("\n2. Vendor Verification")
    check_vendor(
        request["vendor_id"],
        request["vendors"]
    )

    print("\n3. Quotation Validation")
    check_quotations(
        request["amount"],
        request["quotations"]
    )

    print("\n4. Approval Hierarchy")
    check_approval(request["amount"])

    print("\n5. Purchase Splitting")
    detect_purchase_splitting(request["requests"])

    print("\n6. Duplicate Detection")
    check_duplicate(request["requests"])

    print("\n7. Employee Limit")
    check_employee_limit(request)

    print("\n8. Department Validation")
    check_employee_department(request)

    print("\n9. Employee Status")
    check_employee_status(request)

    print("\n10. Employee ID Validation")
    check_employee_id(request)

    print("\n========== ALL 10 POLICIES COMPLETED ==========")