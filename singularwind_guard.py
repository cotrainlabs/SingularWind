"""Decision-envelope freshness guard for SingularWind."""

import math
from typing import Any, Dict, List


def _is_finite_number(val: Any) -> bool:
    if isinstance(val, bool):
        return False
    if not isinstance(val, (int, float)):
        return False
    return math.isfinite(val)


def evaluate(envelope: Any, candidate_digest: Any, now: Any) -> Dict[str, Any]:
    """Evaluate whether an envelope permits action for a candidate digest at time now.

    Returns a JSON-serializable dictionary with:
        allowed: bool
        reasons: List[str]
    """
    reasons: List[str] = []

    if not _is_finite_number(now):
        reasons.append("Current time 'now' must be a finite number and not boolean.")

    if not isinstance(candidate_digest, str) or candidate_digest == "":
        reasons.append("Candidate digest must be a non-empty string.")

    if not isinstance(envelope, dict):
        reasons.append("Envelope must be a dictionary.")
        return {"allowed": False, "reasons": reasons}

    env_digest = envelope.get("candidate_digest")
    if not isinstance(env_digest, str) or env_digest == "":
        reasons.append("Envelope candidate_digest must be a non-empty string.")
    elif isinstance(candidate_digest, str) and candidate_digest != "" and env_digest != candidate_digest:
        reasons.append(f"Candidate digest mismatch: expected '{candidate_digest}', got '{env_digest}'.")

    if "expires_at" not in envelope:
        reasons.append("Missing 'expires_at' in envelope.")
    else:
        expires_at = envelope.get("expires_at")
        if not _is_finite_number(expires_at):
            reasons.append("Envelope 'expires_at' must be a finite number and not boolean.")
        elif _is_finite_number(now):
            if expires_at <= now:
                reasons.append(f"Envelope expired: expires_at ({expires_at}) <= now ({now}).")

    if "approved" not in envelope:
        reasons.append("Missing 'approved' in envelope.")
    else:
        approved = envelope.get("approved")
        if not (isinstance(approved, bool) and approved is True):
            reasons.append("Envelope 'approved' must be exactly True.")

    if "evidence_complete" not in envelope:
        reasons.append("Missing 'evidence_complete' in envelope.")
    else:
        evidence_complete = envelope.get("evidence_complete")
        if not (isinstance(evidence_complete, bool) and evidence_complete is True):
            reasons.append("Envelope 'evidence_complete' must be exactly True.")

    if "effect_status" not in envelope:
        reasons.append("Missing 'effect_status' in envelope.")
    else:
        effect_status = envelope.get("effect_status")
        if not isinstance(effect_status, str) or effect_status != "confirmed":
            reasons.append("Envelope 'effect_status' must be exactly 'confirmed'.")

    allowed = len(reasons) == 0
    return {
        "allowed": allowed,
        "reasons": reasons,
    }
