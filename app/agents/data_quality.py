import pandas as pd


class DataQualityAgent:

    @staticmethod
    def analyze(df: pd.DataFrame):

        total_rows = len(df)
        total_columns = len(df.columns)

        missing_values = df.isnull().sum().sum()
        duplicate_rows = df.duplicated().sum()

        total_cells = total_rows * total_columns

        completeness = (
            ((total_cells - missing_values) / total_cells) * 100
            if total_cells > 0 else 0
        )

        issues = []

        if missing_values > 0:
            issues.append(f"{missing_values} missing values found.")

        if duplicate_rows > 0:
            issues.append(f"{duplicate_rows} duplicate rows found.")

        if not issues:
            issues.append("No major data quality issues detected.")

        recommendations = []

        if missing_values > 0:
            recommendations.append(
                "Fill missing values before analysis."
            )

        if duplicate_rows > 0:
            recommendations.append(
                "Remove duplicate rows."
            )

        if not recommendations:
            recommendations.append(
                "Dataset is ready for AI analysis."
            )

        return {
            "rows": total_rows,
            "columns": total_columns,
            "missing_values": int(missing_values),
            "duplicate_rows": int(duplicate_rows),
            "quality_score": round(completeness, 2),
            "issues": issues,
            "recommendations": recommendations
        }