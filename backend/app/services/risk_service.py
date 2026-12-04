from backend.app.models.device import Device


class RiskService:

    @staticmethod
    def assess(device: Device):

        score = 0
        reasons = []

        if device.device_type.lower() == "unknown":
            score += 15
            reasons.append("Device type is unidentified")

        if device.hostname.lower() == "unknown":
            score += 10
            reasons.append("Hostname is unidentified")

        if not device.mac_address:
            score += 15
            reasons.append("MAC address is unavailable")

        score = min(score, 100)

        if score >= 80:
            severity = "critical"
        elif score >= 60:
            severity = "high"
        elif score >= 40:
            severity = "medium"
        elif score >= 20:
            severity = "low"
        else:
            severity = "info"

        return {
            "device_id": device.id,
            "risk_score": score,
            "severity": severity,
            "reasons": reasons
        }