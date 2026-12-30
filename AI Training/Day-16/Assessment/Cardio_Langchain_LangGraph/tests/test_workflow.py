import unittest
from unittest.mock import patch

from models.ai_model import SurgeryRequest, SurgeryResponse
from workflows.ai_workflow import workflow


class StubChain:
    def __init__(self, response):
        self.response = response
        self.state = None

    def invoke(self, state):
        self.state = state
        return self.response


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.request = SurgeryRequest(
            patient_id="patient-1",
            patient_name="Test Patient",
            doctor_id="doctor-1",
            doctor_name="Test Doctor",
            surgery_type="test procedure",
            surgery_status="Successful",
            patient_condition="Stable",
            surgery_comments="test case",
        )
        self.response = SurgeryResponse(
            patient_id="patient-1",
            patient_name="Test Patient",
            doctor_name="Test Doctor",
            surgery_status="Successful",
            doctor_performance="Positive outcome recorded",
            change_doctor_recommended=False,
            final_decision="Continue with the existing doctor",
            comments="Test response",
            recommendations=["Confirm records with the care team"],
        )

    def test_successful_stable_case_continues_with_existing_doctor(self):
        stub = StubChain(self.response)
        with patch(
            "workflows.ai_workflow.get_surgery_chain",
            return_value=stub,
        ):
            result = workflow.invoke(self.request.model_dump())

        self.assertEqual(
            result["status"],
            "Successful surgery with stable condition; continue with the existing doctor.",
        )
        self.assertEqual(result["referral_status"], "Not indicated")
        self.assertFalse(result["escalation_required"])
        self.assertEqual(result["response"], self.response)

    def test_unsuccessful_stable_case_recommends_review_and_referral(self):
        request = self.request.model_copy(
            update={"surgery_status": "Unsuccessful"}
        )
        with patch(
            "workflows.ai_workflow.get_surgery_chain",
            return_value=StubChain(self.response),
        ):
            result = workflow.invoke(request.model_dump())

        self.assertIn("subject to clinical approval", result["status"])
        self.assertEqual(
            result["referral_status"],
            "Recommended, subject to clinical approval",
        )
        self.assertFalse(result["escalation_required"])
        self.assertEqual(result["response"], self.response)

    def test_critical_case_escalates_regardless_of_surgery_outcome(self):
        for surgery_status in ("Successful", "Unsuccessful"):
            request = self.request.model_copy(
                update={
                    "surgery_status": surgery_status,
                    "patient_condition": "Critical",
                }
            )
            with self.subTest(surgery_status=surgery_status):
                with patch(
                    "workflows.ai_workflow.get_surgery_chain",
                    return_value=StubChain(self.response),
                ):
                    result = workflow.invoke(request.model_dump())

                self.assertIn("immediately escalate", result["status"])
                self.assertTrue(result["escalation_required"])


if __name__ == "__main__":
    unittest.main()
