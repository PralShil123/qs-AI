import pandas as pd


class HRAgent:

    @staticmethod
    def analyze(df: pd.DataFrame):

        result = {}

        # Total Employees
        total_employees = len(df)
        result["total_employees"] = total_employees

        # Attrition Rate
        if "Attrition" in df.columns:
            attrition_count = (df["Attrition"] == "Yes").sum()
            attrition_rate = round((attrition_count / total_employees) * 100, 2)
        else:
            attrition_count = 0
            attrition_rate = 0

        result["attrition_rate"] = attrition_rate

        # Average Age
        if "Age" in df.columns:
            result["average_age"] = round(df["Age"].mean(), 2)
        else:
            result["average_age"] = 0

        # Average Monthly Income
        if "MonthlyIncome" in df.columns:
            result["average_monthly_income"] = round(
                df["MonthlyIncome"].mean(), 2
            )
        else:
            result["average_monthly_income"] = 0

        # Overtime Percentage
        if "OverTime" in df.columns:
            overtime_percentage = round(
                (df["OverTime"] == "Yes").sum()
                / total_employees
                * 100,
                2,
            )
        else:
            overtime_percentage = 0

        result["overtime_percentage"] = overtime_percentage

        # Department Attrition
        department_attrition = {}

        if "Department" in df.columns and "Attrition" in df.columns:
            department_attrition = (
                df[df["Attrition"] == "Yes"]
                .groupby("Department")
                .size()
                .to_dict()
            )

        result["department_attrition"] = department_attrition

        # Job Role Attrition
        jobrole_attrition = {}

        if "JobRole" in df.columns and "Attrition" in df.columns:
            jobrole_attrition = (
                df[df["Attrition"] == "Yes"]
                .groupby("JobRole")
                .size()
                .to_dict()
            )

        result["jobrole_attrition"] = jobrole_attrition

        # Highest Attrition Department
        if department_attrition:
            highest_department = max(
                department_attrition,
                key=department_attrition.get,
            )
        else:
            highest_department = "N/A"

        result["highest_attrition_department"] = highest_department

        # Highest Attrition Job Role
        if jobrole_attrition:
            highest_jobrole = max(
                jobrole_attrition,
                key=jobrole_attrition.get,
            )
        else:
            highest_jobrole = "N/A"

        result["highest_attrition_job_role"] = highest_jobrole

        # Recommendations
        recommendations = []

        if attrition_rate > 15:
            recommendations.append(
                "High employee attrition detected. Review retention strategies."
            )

        if overtime_percentage > 25:
            recommendations.append(
                "High overtime may contribute to employee burnout."
            )

        if highest_department != "N/A":
            recommendations.append(
                f"Focus retention efforts in the {highest_department} department."
            )

        if highest_jobrole != "N/A":
            recommendations.append(
                f"Review workload and career growth for {highest_jobrole} employees."
            )

        if len(recommendations) == 0:
            recommendations.append(
                "HR metrics look healthy. Continue monitoring workforce trends."
            )

        result["recommendations"] = recommendations

        return result