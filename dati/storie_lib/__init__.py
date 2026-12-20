from . import (
    batch2_a,
    batch2_b,
    batch2_c,
    batch2_d,
    batch2_e,
    book_002_conversazioni,
    book_011_carnegie,
    book_021_cialdini,
    book_041_kahneman,
    book_051_housel,
    book_061_covey,
    book_071_deepwork,
    book_081_suntzu,
    book_091_ownership,
    book_101_zerotoone,
    book_111_norman,
)

BOOKS_SCENES = {
    2: book_002_conversazioni.SCENES,
    11: book_011_carnegie.SCENES,
    21: book_021_cialdini.SCENES,
    41: book_041_kahneman.SCENES,
    51: book_051_housel.SCENES,
    61: book_061_covey.SCENES,
    71: book_071_deepwork.SCENES,
    81: book_081_suntzu.SCENES,
    91: book_091_ownership.SCENES,
    101: book_101_zerotoone.SCENES,
    111: book_111_norman.SCENES,
}

for _mod in (batch2_a, batch2_b, batch2_c, batch2_d, batch2_e):
    for _bid, _scenes in _mod.SCENES_BY_BOOK.items():
        assert _bid not in BOOKS_SCENES, f"Duplicate book id {_bid}"
        BOOKS_SCENES[_bid] = _scenes

EXPECTED_COUNTS = {
    # Batch 1 (11 books, 108 scenes)
    11: 11, 21: 12, 41: 14, 51: 11, 2: 9,
    61: 12, 71: 10, 81: 8, 91: 7, 101: 7, 111: 7,
    # Batch 2A (5 books, 35 scenes)
    121: 7, 131: 7, 141: 7, 151: 7, 161: 7,
    # Batch 2B (5 books, 38 scenes)
    171: 7, 1: 9, 79: 8, 104: 7, 168: 7,
    # Batch 2C (5 books, 44 scenes)
    8: 7, 22: 9, 6: 9, 28: 9, 12: 10,
    # Batch 2D (5 books, 42 scenes)
    15: 9, 62: 11, 65: 8, 124: 7, 135: 7,
    # Batch 2E (5 books, 44 scenes)
    74: 9, 60: 7, 55: 10, 53: 8, 59: 10,
}

assert len(BOOKS_SCENES) == 36, f"Expected 36 books, got {len(BOOKS_SCENES)}"
for bid, expected in EXPECTED_COUNTS.items():
    actual = len(BOOKS_SCENES[bid])
    assert actual == expected, f"Book {bid}: expected {expected} scenes, got {actual}"

TOTAL_SCENES = sum(EXPECTED_COUNTS.values())
assert TOTAL_SCENES == 311, f"Expected 311 scenes, got {TOTAL_SCENES}"
