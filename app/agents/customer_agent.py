import pandas as pd


class CustomerAgent:

    @staticmethod
    def analyze(df: pd.DataFrame):

        result = {}

        # Total Customers
        total_customers = len(df)
        result["total_customers"] = total_customers

        # Average Income
        if "Income" in df.columns:
            result["average_income"] = round(df["Income"].mean(), 2)
        else:
            result["average_income"] = 0

        # Total Spending
        spending_columns = [
            "MntWines",
            "MntFruits",
            "MntMeatProducts",
            "MntFishProducts",
            "MntSweetProducts",
            "MntGoldProds",
        ]

        available_columns = [
            col for col in spending_columns if col in df.columns
        ]

        if available_columns:
            df["TotalSpending"] = df[available_columns].sum(axis=1)
            result["average_spending"] = round(
                df["TotalSpending"].mean(), 2
            )
        else:
            result["average_spending"] = 0

        # High Value Customers
        if "TotalSpending" in df.columns:
            high_value = df[df["TotalSpending"] > 1000]
            result["high_value_customers"] = len(high_value)
        else:
            result["high_value_customers"] = 0

        # Education Distribution
        if "Education" in df.columns:
            result["education_distribution"] = (
                df["Education"]
                .value_counts()
                .to_dict()
            )
        else:
            result["education_distribution"] = {}

        # Marital Status
        if "Marital_Status" in df.columns:
            result["marital_status_distribution"] = (
                df["Marital_Status"]
                .value_counts()
                .to_dict()
            )
        else:
            result["marital_status_distribution"] = {}

        # Highest Spending Category
        highest_category = "N/A"

        if available_columns:
            totals = df[available_columns].sum()
            highest_category = totals.idxmax()

        result["highest_spending_category"] = highest_category

        # Recommendations
        recommendations = []

        if result["average_income"] < 50000:
            recommendations.append(
                "Focus on affordable marketing campaigns."
            )

        if result["high_value_customers"] > 0:
            recommendations.append(
                "Launch loyalty programs for high-value customers."
            )

        if highest_category != "N/A":
            recommendations.append(
                f"Promote products related to {highest_category}."
            )

        if not recommendations:
            recommendations.append(
                "Customer purchasing behavior appears stable."
            )

        result["recommendations"] = recommendations

        return result