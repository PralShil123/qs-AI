import pandas as pd

from app.agents.data_quality import DataQualityAgent
from app.agents.dataset_classifier import DatasetClassifier
from app.agents.hr_agent import HRAgent
from app.agents.customer_agent import CustomerAgent
from app.agents.strategy_agent import StrategyAgent
from app.services.gemini_service import GeminiService


class UploadService:

    @staticmethod
    def load_file(file_path):
        """
        Load CSV or Excel file.
        """

        if file_path.endswith(".csv"):
            return pd.read_csv(file_path)

        elif file_path.endswith(".xlsx"):
            return pd.read_excel(file_path)

        else:
            raise Exception("Unsupported file format")

    @staticmethod
    def analyze_dataset(file_path, business_goal):

        # -----------------------------------
        # Load Dataset
        # -----------------------------------
        df = UploadService.load_file(file_path)

        # -----------------------------------
        # Data Quality
        # -----------------------------------
        quality_report = DataQualityAgent.analyze(df)

        # -----------------------------------
        # Dataset Classification
        # -----------------------------------
        dataset_type = DatasetClassifier.classify(df)

        hr_analysis = None
        customer_analysis = None

        # -----------------------------------
        # HR Analysis
        # -----------------------------------
        if dataset_type == "HR":
            hr_analysis = HRAgent.analyze(df)

        # -----------------------------------
        # Customer Analysis
        # -----------------------------------
        elif dataset_type == "Customer":
            customer_analysis = CustomerAgent.analyze(df)

        # -----------------------------------
        # Strategy Agent
        # -----------------------------------
        strategy_report = StrategyAgent.generate_strategy(
            business_goal=business_goal,
            dataset_type=dataset_type,
            quality_report=quality_report,
            hr_analysis=hr_analysis,
            customer_analysis=customer_analysis
        )

        # -----------------------------------
        # Select Analysis
        # -----------------------------------
        analysis = hr_analysis if dataset_type == "HR" else customer_analysis

        # -----------------------------------
        # Gemini Enterprise Report
        # -----------------------------------
        try:

            gemini = GeminiService()

            enterprise_report = gemini.generate_summary(
                business_goal=business_goal,
                dataset_type=dataset_type,
                quality_report=quality_report,
                analysis=analysis,
                strategy_report=strategy_report
            )

            if not enterprise_report:
                enterprise_report = "# Enterprise Report\n\nReport generation unavailable at this time."

        except Exception as e:

            enterprise_report = "# Enterprise Report\n\nReport generation unavailable at this time."

        # -----------------------------------
        # Return Everything
        # -----------------------------------
        return {

            "dataframe": df,

            "business_goal": business_goal,

            "dataset_type": dataset_type,

            "quality_report": quality_report,

            "hr_analysis": hr_analysis,

            "customer_analysis": customer_analysis,

            "strategy_report": strategy_report,

            "enterprise_report": enterprise_report

        }