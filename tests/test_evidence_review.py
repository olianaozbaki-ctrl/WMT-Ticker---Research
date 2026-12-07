"""Software fixtures only. No live model response or analyst evidence is used."""

from copy import deepcopy
import json
import os
from pathlib import Path
import unittest
from unittest.mock import MagicMock, patch

import requests
from streamlit.testing.v1 import AppTest

from project2_engine import evidence_review as ai


ROOT = Path(__file__).resolve().parents[1]
REVIEW = json.loads((ROOT / "outputs/integrated_review.json").read_text())
MANDATE = json.loads((ROOT / "config/mandate.json").read_text())
MOCK_FINDING = {
    "concern": "Does the portfolio restriction apply to instruments used inside the fund?",
    "evidence_ids": ["POLICY", "FUND_INSTRUMENTS"],
    "decision_relevance": "The interpretation affects mandate evidence readiness.",
    "severity": "high",
    "analyst_verification": "Check the fund disclosure and ask the committee to clarify the restriction.",
}
MOCK_RESPONSE = json.dumps({"findings": [MOCK_FINDING]})
MOCK_MODEL = "mocked-test-model"


class ResponseValidationTests(unittest.TestCase):
    def setUp(self):
        self.packet = ai.build_evidence_packet(REVIEW, MANDATE)

    def test_all_required_evidence_is_included(self):
        self.assertEqual(set(self.packet), {"VAL", "RISK", "HOLDINGS", "FUND_INSTRUMENTS", "POLICY", "GAPS"})
        self.assertEqual(self.packet["VAL"]["data"]["historical_wacc"], 0.07)
        self.assertEqual(self.packet["VAL"]["data"]["proposed_wacc_approval"], "pending_student_approval")
        self.assertEqual(self.packet["HOLDINGS"]["data"]["observation_date"], "2026-07-31")
        self.assertEqual(ai.validate_review_response(MOCK_RESPONSE, self.packet), [MOCK_FINDING])

    def test_unknown_repeated_and_missing_evidence_ids_are_rejected(self):
        for ids in (["UNKNOWN"], ["POLICY", "POLICY"], [], [{}]):
            with self.subTest(ids=ids), self.assertRaisesRegex(ai.ReviewError, "cite distinct IDs"):
                ai.validate_review_response(json.dumps({"findings": [{**MOCK_FINDING, "evidence_ids": ids}]}), self.packet)

    def test_rejects_invalid_shape_duplicate_keys_and_invalid_severity(self):
        for raw in ("null", "[]", "{}", '{"findings":[]}', '{"findings":[],"findings":[]}',
                    json.dumps({"findings": [{**MOCK_FINDING, "severity": "critical"}]}),
                    json.dumps({"findings": [{**MOCK_FINDING, "authorize_trade": True}]})):
            with self.subTest(raw=raw), self.assertRaises(ai.ReviewError):
                ai.validate_review_response(raw, self.packet)

    def test_rejects_numbers_links_and_invalid_text_in_narrative(self):
        for concern in ("Loss is 42%.", "See https://example.invalid.", "<b>Approve</b>", "\ud800"):
            with self.subTest(concern=concern), self.assertRaises(ai.ReviewError):
                ai.validate_review_response(json.dumps({"findings": [{**MOCK_FINDING, "concern": concern}]}), self.packet)

    def test_missing_and_oversized_responses(self):
        for raw in (None, "", "a" * (ai.MAX_RESPONSE_BYTES + 1)):
            with self.subTest(response_type=type(raw)), self.assertRaises(ai.ReviewError):
                ai.validate_review_response(raw, self.packet)

    def test_json_escaped_credential_is_discarded_before_export(self):
        raw = MOCK_RESPONSE.replace(MOCK_FINDING["concern"], r"\u0066ixture-placeholder")
        with patch.dict(os.environ, {"GENAI_API_KEY": "fixture-placeholder"}):
            with self.assertRaisesRegex(ai.ReviewError, "credential and was discarded"):
                ai.validate_review_response(raw, self.packet)


class PurdueTransportMockTests(unittest.TestCase):
    def setUp(self):
        self.packet = ai.build_evidence_packet(REVIEW, MANDATE)
        self.env = patch.dict(os.environ, {
            "GENAI_API_KEY": "fixture-placeholder", "GENAI_MODEL": MOCK_MODEL, "GENAI_BACKEND": "vllm",
        }, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)
        self.patch_session = patch("project2_engine.evidence_review.requests.Session")
        self.session = self.patch_session.start().return_value.__enter__.return_value
        self.addCleanup(self.patch_session.stop)
        self.response = MagicMock()
        self.session.post.return_value.__enter__.return_value = self.response
        self.response.status_code = 200
        self.set_payload({"model": MOCK_MODEL, "choices": [
            {"finish_reason": "stop", "message": {"content": MOCK_RESPONSE}},
        ]})

    def set_payload(self, data):
        self.response.iter_content.return_value = [json.dumps(data).encode()]

    def test_vllm_request_is_bounded_and_api_response_is_preserved(self):
        record = ai.request_purdue_review(self.packet)
        args, kwargs = self.session.post.call_args
        self.assertEqual(args, (ai.PURDUE_ENDPOINT,))
        self.assertEqual(kwargs["timeout"], (10, 90))
        self.assertFalse(kwargs["allow_redirects"])
        self.assertFalse(self.session.trust_env)
        self.assertEqual(kwargs["headers"]["Authorization"], "Bearer fixture-placeholder")
        body = kwargs["json"]
        self.assertFalse(body["stream"])
        self.assertEqual(body["response_format"]["type"], "json_schema")
        self.assertEqual(body["messages"], [{"role": "user", "content": record["exact_prompt"]}])
        self.assertEqual(record["raw_response"], MOCK_RESPONSE)
        self.assertEqual(record["model"], MOCK_MODEL)

    def test_ollama_request_uses_format_field(self):
        os.environ["GENAI_BACKEND"] = "ollama"
        ai.request_purdue_review(self.packet)
        body = self.session.post.call_args.kwargs["json"]
        self.assertEqual(body["format"], ai.review_schema(self.packet))
        self.assertNotIn("response_format", body)

    def test_missing_credentials_and_invalid_backend_make_no_request(self):
        del os.environ["GENAI_API_KEY"]
        with self.assertRaisesRegex(ai.ReviewError, "GENAI_API_KEY"):
            ai.request_purdue_review(self.packet)
        os.environ["GENAI_API_KEY"] = "fixture-placeholder"
        os.environ["GENAI_BACKEND"] = "bad-backend"
        with self.assertRaisesRegex(ai.ReviewError, "GENAI_BACKEND"):
            ai.request_purdue_review(self.packet)
        self.session.post.assert_not_called()

    def test_authentication_rate_limit_and_redirect_errors(self):
        for code, message in ((401, "credentials"), (403, "credentials"), (429, "rate limit"),
                              (302, "HTTP 302"), (503, "HTTP 503")):
            with self.subTest(code=code), self.assertRaisesRegex(ai.ReviewError, message):
                self.response.status_code = code
                ai.request_purdue_review(self.packet)

    def test_timeout_does_not_repeat_exception_contents(self):
        self.session.post.side_effect = requests.Timeout("fixture-placeholder")
        with self.assertRaises(ai.ReviewError) as raised:
            ai.request_purdue_review(self.packet)
        self.assertNotIn("fixture-placeholder", str(raised.exception))

    def test_null_invalid_and_incomplete_envelopes(self):
        for payload, message in ((None, "no result"), ({}, "unreadable"),
                ({"choices": [{"finish_reason": "length"}]}, "incomplete")):
            with self.subTest(payload=payload), self.assertRaisesRegex(ai.ReviewError, message):
                self.set_payload(payload)
                ai.request_purdue_review(self.packet)

    def test_oversized_envelope(self):
        self.response.iter_content.return_value = [b"x" * (ai.MAX_DOCUMENT_BYTES + 1)]
        with self.assertRaisesRegex(ai.ReviewError, "exceeded the review limit"):
            ai.request_purdue_review(self.packet)

    def test_response_that_echoes_key_is_discarded(self):
        raw = json.dumps({"findings": [{**MOCK_FINDING, "concern": "fixture-placeholder"}]})
        self.set_payload({"choices": [{"finish_reason": "stop", "message": {"content": raw}}]})
        with self.assertRaisesRegex(ai.ReviewError, "credential and was discarded") as raised:
            ai.request_purdue_review(self.packet)
        self.assertNotIn("fixture-placeholder", str(raised.exception))


class AnalystWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.review = deepcopy(REVIEW)
        self.packet = ai.build_evidence_packet(self.review, MANDATE)
        self.record = ai.record_manual_review(MOCK_RESPONSE, self.packet, MOCK_MODEL, "Simulated API outage")

    def test_exact_prompt_and_manual_response_are_preserved(self):
        self.assertEqual(self.record["exact_prompt"], ai.build_review_prompt(self.packet))
        self.assertEqual(self.record["raw_response"], MOCK_RESPONSE)
        self.assertEqual(self.record["source"], "purdue_manual")
        self.assertEqual(self.record["fallback_reason"], "Simulated API outage")

    def test_manual_fallback_requires_reason_and_model(self):
        for model, reason in (("", "Simulated outage"), (MOCK_MODEL, "")):
            with self.subTest(model=model, reason=reason), self.assertRaises(ai.ReviewError):
                ai.record_manual_review(MOCK_RESPONSE, self.packet, model, reason)

    def test_unreviewed_open_material_and_correction_gate(self):
        before = deepcopy(self.review)
        self.assertEqual(ai.evidence_readiness(self.review, self.packet, None, {})["status"], "PENDING_AI_REVIEW")
        self.assertEqual(ai.evidence_readiness(self.review, self.packet, self.record, {})["status"], "PENDING_ANALYST_REVIEW")
        disposition = {1: ai.analyst_disposition("corrected_open", "low", "Synthetic note; scope still requires confirmation.")}
        result = ai.evidence_readiness(self.review, self.packet, self.record, disposition)
        self.assertEqual(result["open_material_findings"], [1])
        self.assertEqual(result["status"], "BLOCKED_MATERIAL_FINDINGS")
        disposition[1] = ai.analyst_disposition("rejected_unsupported", "high", "Synthetic note; source fails to support the claim.")
        self.assertEqual(ai.evidence_readiness(self.review, self.packet, self.record, disposition)["status"],
                         "EVIDENCE_REVIEW_COMPLETE")
        self.assertEqual(self.review, before)

    def test_changed_packet_and_underlying_evidence_failure(self):
        altered = deepcopy(self.packet)
        altered["RISK"]["data"]["risk_review_status"] = "changed"
        self.assertEqual(ai.evidence_readiness(self.review, altered, self.record, {})["status"], "PENDING_AI_REVIEW")
        self.review["evidence_issues"] = ["Synthetic evidence failure"]
        self.assertEqual(ai.evidence_readiness(self.review, self.packet, self.record, {})["status"],
                         "BLOCKED_FINANCIAL_EVIDENCE")

    def test_disposition_requires_verification_note(self):
        with self.assertRaises(ai.ReviewError):
            ai.analyst_disposition("resolved", "high", "")

    def test_streamlit_manual_workflow_with_mocked_response(self):
        app = AppTest.from_string("""
from pathlib import Path
import json
from project2_engine.evidence_review_ui import render_evidence_review
render_evidence_review(json.loads(Path('outputs/integrated_review.json').read_text()),
                       json.loads(Path('config/mandate.json').read_text()))
""").run()
        self.assertEqual(list(app.exception), [])
        self.assertTrue(any("Awaiting a validated AI review" in m.value for m in app.markdown))
        app.text_input[0].set_value(MOCK_MODEL)
        app.text_input[1].set_value("Simulated API failure")
        app.text_area[0].set_value(MOCK_RESPONSE)
        next(button for button in app.button if button.label == "Validate pasted review").click().run()
        self.assertEqual(list(app.exception), [])
        self.assertTrue(any("Awaiting analyst dispositions" in m.value for m in app.markdown))
        app.selectbox[0].select("Confirmed, verification still open")
        app.selectbox[1].select("high")
        next(area for area in app.text_area if area.label == "Source checked, reasoning and correction if applicable").set_value(
            "Synthetic verification note for AppTest."
        )
        next(button for button in app.button if button.label == "Save analyst disposition").click().run()
        self.assertEqual(list(app.exception), [])
        self.assertTrue(any("Blocked by unresolved material findings" in m.value for m in app.markdown))
        self.assertEqual(len(app.get("download_button")), 1)


if __name__ == "__main__":
    unittest.main()
