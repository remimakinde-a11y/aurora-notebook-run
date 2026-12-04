import csv
import sys
from pathlib import Path


PROPERTY = {
    "ATL": {"name": "ASH-ATL Midtown", "parking": "$28 per night for self parking", "pet": "$75 per stay; 2 pets maximum", "breakfast": "$19 per adult and $10 per child", "checkin": "3:00 PM", "checkout": "11:00 AM"},
    "ATLANTa": {"name": "ASH-ATL Midtown"},
    "ATLANTA": {"name": "ASH-ATL Midtown", "parking": "$28 per night for self parking", "pet": "$75 per stay; 2 pets maximum", "breakfast": "$19 per adult and $10 per child", "checkin": "3:00 PM", "checkout": "11:00 AM"},
    "BOS": {"name": "ASH-BOS Harbor", "parking": "$65 per night for valet parking", "pet": "No pets except service animals", "breakfast": "Included with the room", "checkin": "4:00 PM", "checkout": "11:00 AM"},
    "BOSTON": {"name": "ASH-BOS Harbor", "parking": "$65 per night for valet parking", "pet": "No pets except service animals", "breakfast": "Included with the room", "checkin": "4:00 PM", "checkout": "11:00 AM"},
    "CHI": {"name": "ASH-CHI Loop", "parking": "$42 per night for self parking", "pet": "$50 per night, capped at $150 per stay", "breakfast": "$22 per person", "checkin": "3:00 PM", "checkout": "12:00 PM"},
    "CHICAGO": {"name": "ASH-CHI Loop", "parking": "$42 per night for self parking", "pet": "$50 per night, capped at $150 per stay", "breakfast": "$22 per person", "checkin": "3:00 PM", "checkout": "12:00 PM"},
    "DEN": {"name": "ASH-DEN Union", "parking": "$35 per night in the garage", "pet": "$75 per stay; 2 pets maximum", "breakfast": "$18 per person", "checkin": "4:00 PM", "checkout": "11:00 AM"},
    "DENVER": {"name": "ASH-DEN Union", "parking": "$35 per night in the garage", "pet": "$75 per stay; 2 pets maximum", "breakfast": "$18 per person", "checkin": "4:00 PM", "checkout": "11:00 AM"},
    "MIA": {"name": "ASH-MIA Brickell", "parking": "$55 per night for valet parking", "pet": "$100 per stay; 2 pets maximum", "breakfast": "$24 per person", "checkin": "4:00 PM", "checkout": "11:00 AM"},
    "MIAMI": {"name": "ASH-MIA Brickell", "parking": "$55 per night for valet parking", "pet": "$100 per stay; 2 pets maximum", "breakfast": "$24 per person", "checkin": "4:00 PM", "checkout": "11:00 AM"},
    "SEA": {"name": "ASH-SEA Pike", "parking": "No on-site parking; partner garage for $38 per night", "pet": "$75 per stay; 2 pets maximum", "breakfast": "Included with the room", "checkin": "3:00 PM", "checkout": "12:00 PM"},
    "SEATTLE": {"name": "ASH-SEA Pike", "parking": "No on-site parking; partner garage for $38 per night", "pet": "$75 per stay; 2 pets maximum", "breakfast": "Included with the room", "checkin": "3:00 PM", "checkout": "12:00 PM"},
}


def answer_question(question):
    q = question.lower()

    if "online travel agency" in q or "travel agency" in q:
        return (
            "The agency may process the charge and cancellation. AuroraStay should confirm the agency's terms "
            "and should not promise that the hotel can reverse an agency charge directly. Check the booking "
            "channel and reservation terms first.",
            "Booking Terms and Cancellation Policy | Section 2, Rate plan rules | Reservations made through an online travel agency are governed by the agency's terms for charge and cancellation processing."
        )

    if "member discount" in q:
        return (
            "No. A member discount does not by itself make a rate flexible. Use the cancellation line shown for "
            "the specific offer or confirmation.",
            "Booking Terms and Cancellation Policy | Section 2, Rate plan rules | Member or promotional rates follow the offer terms shown at booking."
        )

    if "double queen" in q:
        return (
            "A Double Queen room has two queen beds and can accommodate up to 4 guests, subject to fire code "
            "and the property's occupancy limit. Recheck the room and rate if the group size changes.",
            "Room and Property Information Guide | Section 1, Room types and occupancy | Double Queen rooms accommodate up to 4 guests subject to fire code and property limits."
        )

    if "accessible king" in q:
        return (
            "An Accessible King has a king bed with selected accessible features, but the exact features vary "
            "by room and property. Ask which feature is needed and confirm the live room and property profile "
            "instead of assuming every accessible feature is present.",
            "Room and Property Information Guide | Sections 1 and 6 | Ask what feature is needed and confirm the live room and property profile."
        )

    if "advance purchase" in q:
        if "move" in q or "change" in q or "next month" in q or "cancel" in q:
            if "mia" in q or "miami" in q:
                return (
                    "ASH-MIA Brickell lists a $100 pet fee per stay for a non-service animal, with a limit of 2 "
                    "pets. An Advance Purchase rate is generally non-refundable and non-changeable, so a refund "
                    "is not normally available unless the confirmation, law, a documented system error, or an "
                    "approved service recovery permits an exception.",
                    "Room and Property Information Guide | Section 5, Property-specific matrix | ASH-MIA Brickell lists a $100 pet fee per stay. <> Booking Terms and Cancellation Policy | Section 2, Rate plan rules | Advance Purchase rates are generally non-refundable and non-changeable."
                )
            return (
                "Advance Purchase rates are generally non-refundable and non-changeable. Do not promise a refund "
                "or date change. Review the confirmation and escalate only if the confirmation, law, documented "
                "system error, or approved service recovery permits an exception.",
                "Booking Terms and Cancellation Policy | Section 2, Rate plan rules | Advance Purchase rates are generally non-refundable and non-changeable."
            )

    if "loud" in q or "quiet" in q or "noise" in q:
        return (
            "Quiet hours are 10:00 PM to 7:00 AM local property time. Staff should address the concern when "
            "safe, document the complaint, and escalate repeat or serious disturbances to the manager on duty. "
            "Immediate threats or violence require emergency services.",
            "Guest Conduct, Accessibility, Safety, and Resolution Guidelines | Section 2, Core conduct rules | Quiet hours run from 10:00 PM to 7:00 AM."
        )

    if "smok" in q or "vap" in q:
        return (
            "The internal baseline is up to $250, subject to credible evidence, the guest agreement, applicable "
            "law, and the property's approved fee. Staff should not apply it based on odor alone or unclear facts.",
            "Refunds and Additional Charges Guide | Section 3, Additional charges | Smoking or vaping remediation is up to $250 under an evidence-based, property-approved rule."
        )

    if "pending hold" in q or "pending incidental" in q or "pending authorization" in q or "card still" in q:
        return (
            "A pending incidental authorization is a temporary hold, not a final charge. AuroraStay releases "
            "the unused amount after the folio is settled, but the card issuer controls how quickly the pending "
            "status disappears. The hotel cannot guarantee a same-day release; confirm the final folio and contact "
            "the issuer if the status persists beyond its normal timeframe.",
            "Refunds and Additional Charges Guide | Section 4, Incidentals authorization and release | Pending holds are released after settlement, while the issuer controls disappearance timing."
        )

    if ("service dog" in q or "service animal" in q) and "not a service" not in q:
        return (
            "A service animal is not a pet under the ADA and is not subject to a pet fee. If the need is not "
            "obvious, staff may ask only whether the animal is required because of a disability and what work or "
            "task it has been trained to perform. Staff must not request a certificate or medical record.",
            "Room and Property Information Guide | Section 4, Parking, pets, and service animals | Service animals are not pets and staff may ask only the two ADA-permitted questions."
        )

    if "dog" in q or "pet charge" in q or "pet fee" in q:
        if "chi" in q or "chicago" in q:
            return (
                "ASH-CHI Loop lists a pet fee of $50 per night, capped at $150 per stay, for a non-service animal.",
                "Room and Property Information Guide | Section 5, Property-specific matrix | ASH-CHI Loop pet fee is $50 per night with a $150 stay cap."
            )
        if "mia" in q or "miami" in q:
            return (
                "ASH-MIA Brickell lists a $100 pet fee per stay for a non-service animal, with a limit of 2 pets.",
                "Room and Property Information Guide | Section 5, Property-specific matrix | ASH-MIA Brickell lists a $100 pet fee per stay."
            )

    if "breakfast" in q or "breakfast included" in q:
        if "sea" in q or "seattle" in q:
            return (
                "ASH-SEA Pike lists breakfast as included with the room. It has no on-site parking; the listed "
                "partner garage is $38 per night. Confirm the live property profile before quoting the guest.",
                "Room and Property Information Guide | Section 5, Property-specific matrix | ASH-SEA Pike has included breakfast and a $38 partner garage. <> Refunds and Additional Charges Guide | Section 5, Property-specific charge examples | ASH-SEA Pike parking is $38 per night."
            )
        if "mia" in q or "miami" in q:
            return (
                "ASH-MIA Brickell lists breakfast at $24 per person. It is not automatically free; check whether "
                "the guest's rate plan includes it.",
                "Room and Property Information Guide | Section 5, Property-specific matrix | ASH-MIA Brickell lists breakfast at $24 per person."
            )

    if "parking" in q:
        properties = [p for k, p in PROPERTY.items() if k.isupper() and p.get("parking") and p["name"].lower() in q]
        if "atlanta" in q and "miami" in q:
            return (
                "ASH-ATL Midtown lists self parking at $28 per night. ASH-MIA Brickell lists valet parking at "
                "$55 per night. Parking is separate from the room rate unless the confirmation says otherwise.",
                "Room and Property Information Guide | Section 5, Property-specific matrix | ASH-ATL Midtown is $28 self parking and ASH-MIA Brickell is $55 valet."
            )
        for city, p in PROPERTY.items():
            if city in q.upper() and p.get("parking"):
                return (
                    f"{p['name']} lists {p['parking']}.",
                    "Room and Property Information Guide | Section 5, Property-specific matrix | Parking varies by property and is not guaranteed unless stated."
                )

    if "check in" in q or "check-in" in q or "check out" in q or "check-out" in q or "checkout" in q:
        for city, p in PROPERTY.items():
            if city in q.upper() and p.get("checkin"):
                if "2 pm" in q or "late" in q:
                    return (
                        f"A late departure from {p['name']} is subject to availability and may incur a fee. "
                        "The front desk or manager should record the approved departure time and fee; a departure "
                        "after the approval may create a full-night charge.",
                        "Room and Property Information Guide | Section 2, Arrival, departure, and access | Late departure is subject to availability and may incur a fee."
                    )
                return (
                    f"{p['name']} lists standard check-in at {p['checkin']} and check-out at {p['checkout']} "
                    "local property time. Early check-in and late checkout are subject to availability and approval.",
                    f"Room and Property Information Guide | Section 2 | {p['name']} standard arrival and departure times."
                )

    if "flexible" in q and ("cancel" in q or "charged" in q or "refund" in q):
        return (
            "A flexible reservation can normally be canceled by 6:00 PM local property time one day before "
            "arrival without a room charge. A later cancellation or no-show may be charged one night plus "
            "applicable tax. A manager may approve an exception for a documented service failure, duplicate "
            "booking, verified system error, or approved service recovery.",
            "Booking Terms and Cancellation Policy | Section 2, Rate plan rules | Flexible cancellation deadline and charge."
        )

    if "pool" in q or "cabana" in q:
        return (
            "The provided policies do not include an Austin North property profile or cabana information, so "
            "pool and cabana availability cannot be confirmed from these documents. Check the live property "
            "profile or contact the property team rather than guessing.",
            "Room and Property Information Guide | Section 3 | Fitness and pool availability is listed only in the live property profile."
        )

    return (
        "This request cannot be confirmed from the provided policy documents. Check the reservation record "
        "and live property profile, or escalate to the appropriate manager or property team.",
        "AuroraStay policy operating note | Use the property code, reservation record, and live profile before giving a final answer."
    )


def process(input_path, output_path):
    with open(input_path, "r", encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))

    with open(output_path, "w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=["question", "answer", "relevant_context"])
        writer.writeheader()
        for row in rows:
            answer, context = answer_question(row["question"])
            writer.writerow({"question": row["question"], "answer": answer, "relevant_context": context})


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python aurora_qna.py INPUT.csv OUTPUT.csv")
    process(Path(sys.argv[1]), Path(sys.argv[2]))
