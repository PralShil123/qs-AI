class StrategyAgent:
    """
    Enterprise Strategy Agent

    Combines business goal with HR/Customer analysis
    to generate a strategic business report.
    """

    @staticmethod
    def generate_strategy(
        business_goal,
        dataset_type,
        quality_report,
        hr_analysis=None,
        customer_analysis=None,
    ):

        report = {
            "business_goal": business_goal,
            "current_situation": "",
            "risks": [],
            "opportunities": [],
            "strategy": [],
            "expected_business_impact": "",
            "priority": "Medium"
        }

        # -------------------------------------------------
        # HR DATASET
        # -------------------------------------------------
        if dataset_type == "HR" and hr_analysis:

            attrition = hr_analysis.get("attrition_rate", 0)
            overtime = hr_analysis.get("overtime_percentage", 0)

            department = hr_analysis.get(
                "highest_attrition_department",
                "Unknown"
            )

            role = hr_analysis.get(
                "highest_attrition_job_role",
                "Unknown"
            )

            report["current_situation"] = (
                f"The organization currently has an employee attrition "
                f"rate of {attrition}%. "
                f"The {department} department experiences the highest "
                f"attrition while {role} is the most affected role."
            )

            # ----------------------------
            # Risks
            # ----------------------------
            report["risks"] = [
                "High employee turnover",
                "Loss of experienced employees",
                "Reduced productivity",
                "Higher recruitment and training costs"
            ]

            if overtime > 20:
                report["risks"].append(
                    "High overtime may lead to employee burnout."
                )

            # ----------------------------
            # Opportunities
            # ----------------------------
            report["opportunities"] = [
                "Improve employee engagement",
                "Launch career development programs",
                "Optimize workload distribution",
                "Increase employee retention"
            ]

            # ----------------------------
            # Strategy
            # ----------------------------
            report["strategy"] = [
                f"Focus on reducing attrition in {department}.",
                f"Develop a retention program for {role}.",
                "Reduce overtime through workforce planning.",
                "Conduct employee feedback surveys.",
                "Increase internal promotions and career growth."
            ]

            report["expected_business_impact"] = (
                "Reduced attrition, improved productivity, "
                "higher employee satisfaction, lower hiring costs, "
                "and stronger organizational stability."
            )

            if attrition >= 15:
                report["priority"] = "High"

        # -------------------------------------------------
        # CUSTOMER DATASET
        # -------------------------------------------------
        elif dataset_type == "Customer" and customer_analysis:

            customers = customer_analysis.get(
                "total_customers",
                0
            )

            income = customer_analysis.get(
                "average_income",
                0
            )

            report["current_situation"] = (
                f"The organization currently serves "
                f"{customers} customers with an average income "
                f"of {income}."
            )

            report["risks"] = [
                "Customer churn",
                "Declining customer loyalty",
                "Reduced repeat purchases",
                "High customer acquisition costs"
            ]

            report["opportunities"] = [
                "Upsell high-value customers",
                "Introduce loyalty programs",
                "Personalized marketing campaigns",
                "Improve customer retention"
            ]

            report["strategy"] = [
                "Focus marketing on high-value customers.",
                "Launch loyalty and rewards programs.",
                "Use personalized product recommendations.",
                "Improve customer support experience.",
                "Increase cross-selling opportunities."
            ]

            report["expected_business_impact"] = (
                "Higher revenue, improved customer retention, "
                "increased customer lifetime value, and stronger "
                "business growth."
            )

            report["priority"] = "Medium"

        # -------------------------------------------------
        # UNKNOWN DATASET
        # -------------------------------------------------
        else:

            report["current_situation"] = (
                "Dataset type could not be identified."
            )

            report["risks"] = [
                "Unable to generate business strategy."
            ]

            report["opportunities"] = [
                "Upload a supported dataset."
            ]

            report["strategy"] = [
                "Currently only HR and Customer datasets "
                "are supported."
            ]

            report["expected_business_impact"] = (
                "Business impact cannot be estimated."
            )

            report["priority"] = "Low"

        return report