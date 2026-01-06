import sys

def check_data_usage(user, plan_limit, used_data):
    plan_limit = float(plan_limit)
    used_data = float(used_data)

    usage_percent = (used_data / plan_limit) * 100

    if usage_percent <= 70:
        status = "Safe"
    elif usage_percent <= 90:
        status = "Warning"
    else:
        status = "Limit Exceeded"

    return {
        "user": user,
        "plan_limit": plan_limit,
        "used_data": used_data,
        "usage_percent": round(usage_percent, 2),
        "status": status
    }

if __name__ == "__main__":
    if len(sys.argv) == 4:
        user = sys.argv[1]
        plan_limit = sys.argv[2]
        used_data = sys.argv[3]
    else:
        # Default values for Jenkins & Docker
        user = "Aarav"
        plan_limit = "100"
        used_data = "75"

    result = check_data_usage(user, plan_limit, used_data)

    print("User Name:", result["user"])
    print("Plan Limit (GB):", result["plan_limit"])
    print("Used Data (GB):", result["used_data"])
    print("Usage Percentage:", result["usage_percent"], "%")
    print("Status:", result["status"])
