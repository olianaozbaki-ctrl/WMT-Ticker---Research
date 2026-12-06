"""Streamlit controls for generating and disposing of evidence-review findings."""

import json

import streamlit as st

from .evidence_review import (
    DISPOSITIONS,
    SEVERITIES,
    ReviewError,
    analyst_disposition,
    build_evidence_packet,
    build_review_prompt,
    evidence_fingerprint,
    evidence_readiness,
    record_manual_review,
    request_purdue_review,
)


OUTCOME_LABELS = {
    "confirmed_open": "Confirmed, verification still open",
    "resolved": "Verified and resolved",
    "rejected_unsupported": "Rejected as unsupported",
    "corrected_open": "Corrected, verification still open",
    "corrected_resolved": "Corrected and resolved",
}
READINESS_LABELS = {
    "BLOCKED_FINANCIAL_EVIDENCE": "Blocked by the underlying financial evidence",
    "PENDING_AI_REVIEW": "Awaiting a validated AI review",
    "BLOCKED_MATERIAL_FINDINGS": "Blocked by unresolved material findings",
    "PENDING_ANALYST_REVIEW": "Awaiting analyst dispositions",
    "EVIDENCE_REVIEW_COMPLETE": "AI evidence review complete",
}


def _save_review(record):
    st.session_state["capstone_ai_record"] = record
    st.session_state["capstone_ai_dispositions"] = {}


def render_evidence_review(review, mandate):
    st.subheader("Purdue GenAI evidence review")
    st.caption(
        "A validated response still needs your source check. This gate affects evidence-review "
        "readiness only. Portfolio weights, financial calculations and recommendations come from the models."
    )
    packet = build_evidence_packet(review, mandate)
    fingerprint = evidence_fingerprint(packet)
    current = st.session_state.get("capstone_ai_record")
    if current and current["evidence_sha256"] != fingerprint:
        st.info("The evidence changed. Generate a fresh review for this snapshot.")
        current = None

    if st.button("Request Purdue evidence review", key="capstone_request_ai"):
        try:
            with st.spinner("Requesting evidence review from Purdue GenAI Studio"):
                _save_review(request_purdue_review(packet))
            current = st.session_state["capstone_ai_record"]
        except ReviewError as error:
            st.error(str(error))

    with st.expander("Manual fallback and exact prompt"):
        st.write("If the API is unavailable, submit this exact prompt in Purdue GenAI Studio and paste the raw JSON response here.")
        st.code(build_review_prompt(packet), language="text")
        with st.form("capstone_manual_review"):
            model = st.text_input("Purdue model ID")
            reason = st.text_input("Why the API was unavailable")
            raw = st.text_area("Exact Purdue JSON response")
            if st.form_submit_button("Validate pasted review"):
                try:
                    _save_review(record_manual_review(raw, packet, model, reason))
                    current = st.session_state["capstone_ai_record"]
                except ReviewError as error:
                    st.error(str(error))

    dispositions = st.session_state.get("capstone_ai_dispositions", {}) if current else {}
    if current:
        route = "Purdue API" if current["source"] == "purdue_api" else "Manual Purdue response, analyst supplied"
        st.text(f"{route} · {current['model']} · {current['recorded_at_utc']}")
        for index, item in enumerate(current["findings"], 1):
            with st.expander(f"Finding {index} · AI severity {item['severity']}"):
                st.text(item["concern"])
                st.text("Decision relevance: " + item["decision_relevance"])
                st.text("Suggested verification: " + item["analyst_verification"])
                st.json({key: packet[key] for key in item["evidence_ids"]}, expanded=False)
                form_key = f"capstone_disposition_{current['recorded_at_utc']}_{index}"
                with st.form(form_key):
                    existing = dispositions.get(index)
                    outcome = st.selectbox(
                        "Disposition", DISPOSITIONS,
                        index=DISPOSITIONS.index(existing["outcome"]) if existing else None,
                        format_func=OUTCOME_LABELS.__getitem__,
                    )
                    severity = st.selectbox(
                        "Analyst severity", SEVERITIES,
                        index=SEVERITIES.index(existing["severity"]) if existing else None,
                    )
                    note = st.text_area(
                        "Source checked, reasoning and correction if applicable",
                        value=existing["note"] if existing else "", max_chars=2000,
                    )
                    if st.form_submit_button("Save analyst disposition"):
                        try:
                            dispositions[index] = analyst_disposition(outcome, severity, note)
                            st.session_state["capstone_ai_dispositions"] = dispositions
                            st.success("Analyst disposition saved in this session.")
                        except ReviewError as error:
                            st.error(str(error))
    readiness = evidence_readiness(review, packet, current, dispositions)
    st.write(f"**Evidence-review readiness:** {READINESS_LABELS[readiness['status']]}")
    if readiness["unreviewed_findings"]:
        st.caption("Unreviewed findings: " + ", ".join(map(str, readiness["unreviewed_findings"])))
    if readiness["open_material_findings"]:
        st.warning("Open material findings: " + ", ".join(map(str, readiness["open_material_findings"])))
    if current:
        audit = {
            **current, "evidence_packet": packet, "analyst_dispositions": dispositions,
            "evidence_readiness": readiness,
        }
        st.download_button(
            "Download AI review and analyst record",
            data=json.dumps(audit, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
            file_name="purdue_ai_review_record.json", mime="application/json",
        )
