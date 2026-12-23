"""API tests that use a fake LangChain result instead of calling Azure."""

import unittest
from unittest.mock import Mock, patch

from fastapi.testclient import TestClient
from langchain_core.runnables import RunnableLambda
from pydantic import SecretStr

from main import app
from model.ai_student_model import StudentAnalysis
from services.llm_service import EvaluationConfigurationError, _get_evaluation_chain


client = TestClient(app)


def sample_analysis() -> StudentAnalysis:
    """Return a complete report so tests focus on API behavior, not model output."""
    return StudentAnalysis(
        performance_summary="Strong start with room to grow.",
        strengths="Good Python foundation and curiosity.",
        areas_for_improvement="Practice SQL joins and evaluating AI outputs.",
        python_recommendation="Build a small, tested Python application.",
        sql_recommendation="Practice joins, grouping, and subqueries.",
        genai_recommendation="Compare model answers against reliable sources.",
        learning_topics=[
            "Python testing",
            "SQL joins",
            "Data modeling",
            "Prompt design",
            "Model evaluation",
        ],
        practical_assignments=[
            "Analyze a small sales dataset with Python.",
            "Write SQL joins for a sample store.",
            "Create a normalized student database.",
            "Compare answers from two prompts.",
            "Document an AI evaluation workflow.",
        ],
        project_title="Student Learning Progress Tracker",
        project_description="A small app that summarizes learning progress.",
        project_technologies=["Python", "FastAPI", "SQLite"],
        project_requirements="Accept marks and return a clear report.",
        learning_roadmap=[
            "Day 1: Review Python basics.",
            "Day 2: Practice SQL queries.",
            "Day 3: Model a small database.",
            "Day 4: Explore prompt design.",
            "Day 5: Validate model output.",
            "Day 6: Build a small project.",
            "Day 7: Review and improve the project.",
        ],
        career_recommendation=[
            "Junior Python developer",
            "Junior data analyst",
            "AI application developer",
        ],
        motivational_message="Keep practicing and celebrate your progress.",
    )


class StudentEvaluationApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.request_body = {
            "student_id": 12,
            "student_name": "Asha Student",
            "python_marks": 82,
            "sql_marks": 75,
            "genai_marks": 68,
        }

    def test_health_endpoint_returns_ok(self) -> None:
        response = client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_analysis_endpoint_returns_complete_report(self) -> None:
        fake_chain = Mock()
        fake_chain.invoke.return_value = sample_analysis()

        with patch(
            "services.llm_service._get_evaluation_chain",
            return_value=fake_chain,
        ):
            response = client.post("/analyze-student", json=self.request_body)

        self.assertEqual(response.status_code, 200)
        result = response.json()
        self.assertEqual(result["student_id"], 12)
        self.assertEqual(result["student_name"], "Asha Student")
        self.assertEqual(result["python_marks"], 82)
        self.assertEqual(len(result["learning_topics"]), 5)
        self.assertEqual(len(result["practical_assignments"]), 5)
        self.assertEqual(len(result["learning_roadmap"]), 7)
        self.assertEqual(len(result["career_recommendation"]), 3)
        fake_chain.invoke.assert_called_once()

    def test_invalid_marks_are_rejected(self) -> None:
        invalid_request = {**self.request_body, "python_marks": 101}

        response = client.post("/analyze-student", json=invalid_request)

        self.assertEqual(response.status_code, 422)

    def test_missing_azure_settings_return_service_unavailable(self) -> None:
        with patch(
            "services.llm_service._get_evaluation_chain",
            side_effect=EvaluationConfigurationError(
                "Missing required Azure OpenAI setting(s): AZURE_OPENAI_API_KEY"
            ),
        ):
            response = client.post("/analyze-student", json=self.request_body)

        self.assertEqual(response.status_code, 503)
        self.assertIn("AZURE_OPENAI_API_KEY", response.json()["detail"])

    def test_chain_reports_missing_azure_settings(self) -> None:
        with patch.multiple(
            "services.llm_service",
            AZURE_OPENAI_ENDPOINT=None,
            AZURE_OPENAI_DEPLOYMENT=None,
            AZURE_OPENAI_API_KEY=None,
        ):
            with self.assertRaisesRegex(
                EvaluationConfigurationError, "AZURE_OPENAI_ENDPOINT"
            ):
                _get_evaluation_chain()

    def test_chain_uses_azure_v1_base_url_and_deployment_name(self) -> None:
        endpoint = "https://rb-ai-foundry.openai.azure.com/openai/v1"
        deployment = "example-deployment"

        with patch.multiple(
            "services.llm_service",
            AZURE_OPENAI_ENDPOINT=endpoint,
            AZURE_OPENAI_DEPLOYMENT=deployment,
            AZURE_OPENAI_API_KEY="test-key",
        ):
            with patch("services.llm_service.ChatOpenAI") as mock_chat:
                mock_chat.return_value.with_structured_output.return_value = (
                    RunnableLambda(lambda _: sample_analysis())
                )
                _get_evaluation_chain.cache_clear()
                try:
                    chain = _get_evaluation_chain()
                finally:
                    _get_evaluation_chain.cache_clear()

        mock_chat.assert_called_once_with(
            model=deployment,
            base_url=endpoint,
            api_key=SecretStr("test-key"),
        )
        self.assertIsNotNone(chain)

    def test_model_failure_returns_gateway_error(self) -> None:
        fake_chain = Mock()
        fake_chain.invoke.side_effect = RuntimeError("provider unavailable")

        with self.assertLogs("main", level="ERROR"):
            with patch(
                "services.llm_service._get_evaluation_chain",
                return_value=fake_chain,
            ):
                response = client.post("/analyze-student", json=self.request_body)

        self.assertEqual(response.status_code, 502)
        self.assertEqual(
            response.json()["detail"],
            "The student evaluation service could not complete the request.",
        )

    def test_openapi_describes_evaluation_route_and_report_fields(self) -> None:
        response = client.get("/openapi.json")

        self.assertEqual(response.status_code, 200)
        schema = response.json()
        self.assertIn("/analyze-student", schema["paths"])
        report_schema = schema["components"]["schemas"]["StudentResponse"]
        self.assertIn("learning_topics", report_schema["properties"])
        self.assertIn("practical_assignments", report_schema["properties"])
        self.assertEqual(
            report_schema["properties"]["practical_assignments"]["minItems"], 5
        )

    def test_interactive_documentation_pages_are_available(self) -> None:
        for path in ("/docs", "/redoc", "/docs/oauth2-redirect"):
            with self.subTest(path=path):
                response = client.get(path)

                self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
