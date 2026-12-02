from collections.abc import Mapping


_CONTRIBUTORS = (
    "Солнце", "Луна", "Марс", "Меркурий", "Юпитер", "Венера", "Сатурн", "Асцендент",
)
_SIGN_COUNT = 12

# Each tuple gives the 1-based offsets from the corresponding contributor's sign.
_RULES = {
    "Асцендент": (
        (3, 4, 6, 10, 11, 12), (3, 6, 10, 11, 12), (1, 3, 6, 10, 11),
        (1, 2, 4, 6, 8, 10, 11), (1, 2, 4, 5, 6, 7, 9, 10, 11),
        (1, 2, 3, 4, 5, 8, 9), (1, 3, 4, 6, 10, 11), (3, 6, 10, 11),
    ),
    "Солнце": (
        (1, 2, 4, 7, 8, 9, 10, 11), (3, 6, 10, 11), (1, 2, 4, 7, 8, 9, 10, 11),
        (3, 5, 6, 9, 10, 11, 12), (5, 6, 9, 11), (6, 7, 12),
        (1, 2, 4, 7, 8, 9, 10, 11), (3, 4, 6, 10, 11, 12),
    ),
    "Луна": (
        (3, 6, 7, 8, 10, 11), (1, 3, 6, 7, 10, 11), (2, 3, 5, 6, 9, 10, 11),
        (1, 3, 4, 5, 7, 8, 10, 11), (1, 4, 7, 8, 10, 11, 12),
        (3, 4, 5, 7, 9, 10, 11), (3, 5, 6, 11), (3, 6, 10, 11),
    ),
    "Марс": (
        (3, 5, 6, 10, 11), (3, 6, 11), (1, 2, 4, 7, 8, 10, 11),
        (3, 5, 6, 11), (6, 10, 11, 12), (6, 8, 11, 12),
        (1, 4, 7, 8, 9, 10, 11), (1, 3, 6, 10, 11),
    ),
    "Меркурий": (
        (5, 6, 9, 11, 12), (2, 4, 6, 8, 10, 11), (1, 2, 4, 7, 8, 9, 10, 11),
        (1, 3, 5, 6, 9, 10, 11, 12), (6, 8, 11, 12), (1, 2, 3, 4, 5, 8, 9, 11),
        (1, 2, 4, 7, 8, 9, 10, 11), (1, 2, 4, 6, 8, 10, 11),
    ),
    "Юпитер": (
        (1, 2, 3, 4, 7, 8, 9, 10, 11), (2, 5, 7, 9, 11), (1, 2, 4, 7, 8, 10, 11),
        (1, 2, 4, 5, 6, 9, 10, 11), (1, 2, 3, 4, 7, 8, 10, 11),
        (2, 5, 6, 9, 10, 11), (3, 5, 6, 12), (1, 2, 4, 5, 6, 7, 9, 10, 11),
    ),
    "Венера": (
        (8, 11, 12), (1, 2, 3, 4, 5, 8, 9, 11, 12), (3, 4, 6, 9, 11, 12),
        (3, 5, 6, 9, 11), (5, 8, 9, 10, 11), (1, 2, 3, 4, 5, 8, 9, 10, 11),
        (3, 4, 5, 8, 9, 10, 11), (1, 2, 3, 4, 5, 8, 9, 11),
    ),
    "Сатурн": (
        (1, 2, 4, 7, 8, 10, 11), (3, 6, 11), (3, 5, 6, 10, 11, 12),
        (6, 8, 9, 10, 11, 12), (5, 6, 11, 12), (6, 11, 12),
        (3, 5, 6, 11), (1, 3, 4, 6, 10, 11),
    ),
}


def calculate_ashtakavarga(sign_by_body: Mapping[str, int]) -> dict:
    """Calculate raw bindus from zero-based D1 sign indices (Aries = 0)."""
    rows = []
    sav = [0] * _SIGN_COUNT
    for body, rules in _RULES.items():
        bindus = [0] * _SIGN_COUNT
        for contributor, offsets in zip(_CONTRIBUTORS, rules, strict=True):
            start = sign_by_body[contributor]
            for offset in offsets:
                bindus[(start + offset - 1) % _SIGN_COUNT] += 1

        rows.append({
            "body": body,
            "natal_sign_id": sign_by_body[body] + 1,
            "bindus": bindus,
            "total": sum(bindus),
        })
        # SAV sums the seven planetary rows. Lagna already contributes to each.
        if body != "Асцендент":
            sav = [total + score for total, score in zip(sav, bindus, strict=True)]

    return {
        "sign_ids": list(range(1, _SIGN_COUNT + 1)),
        "rows": rows,
        "sav": {"bindus": sav, "total": sum(sav)},
    }
