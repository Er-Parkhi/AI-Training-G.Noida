import unittest
import json

from main import _foundry_error_detail
from langchain_core.output_parsers import PydanticOutputParser
from models.ai_model import SurgeryResponse
from services.llm_service import _foundry_model_endpoint


class AzureErrorDetailTests(unittest.TestCase):
    def test_not_found_identifies_resource_or_deployment(self):
        detail = _foundry_error_detail(404)
        self.assertIn("deployed model", detail)

    def test_authentication_errors_are_distinguished(self):
        self.assertIn("authentication", _foundry_error_detail(401))
        self.assertIn("authentication", _foundry_error_detail(403))

    def test_bad_request_includes_safe_provider_diagnostics(self):
        detail = _foundry_error_detail(
            400, error_code="invalid_request_error", parameter="response_format"
        )
        self.assertIn("response schema", detail)
        self.assertIn("parameter=response_format", detail)

    def test_connection_errors_are_distinguished(self):
        self.assertIn("Could not connect", _foundry_error_detail(None))

    def test_foundry_endpoint_adds_openai_api_path_once(self):
        self.assertEqual(
            _foundry_model_endpoint("https://example.services.ai.azure.com/"),
            "https://example.services.ai.azure.com/openai/v1",
        )
        self.assertEqual(
            _foundry_model_endpoint(
                "https://example.services.ai.azure.com/openai/v1/"
            ),
            "https://example.services.ai.azure.com/openai/v1",
        )

    def test_surgery_response_json_parses_to_pydantic_model(self):
        parser = PydanticOutputParser(pydantic_object=SurgeryResponse)
        value = {
            "patient_id": "p1",
            "patient_name": "Test",
            "doctor_name": "Doctor",
            "surgery_status": "Successful",
            "doctor_performance": "Positive outcome",
            "change_doctor_recommended": False,
            "final_decision": "Continue with existing doctor",
            "comments": "Stable",
            "recommendations": ["Continue routine follow-up"],
        }

        parsed = parser.parse(json.dumps(value))

        self.assertEqual(parsed, SurgeryResponse(**value))


if __name__ == "__main__":
    unittest.main()
