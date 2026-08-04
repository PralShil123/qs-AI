class DatasetClassifier:

    @staticmethod
    def classify(df):

        columns = [col.lower() for col in df.columns]

        # IBM HR Dataset
        if (
            "attrition" in columns
            and "jobrole" in columns
            and "monthlyincome" in columns
        ):
            return "HR"

        # Customer Personality Dataset
        elif (
            "income" in columns
            and "mntwines" in columns
            and "education" in columns
        ):
            return "Customer"

        return "Unknown"