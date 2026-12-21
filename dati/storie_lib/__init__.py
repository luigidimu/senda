from . import (
    batch2_a,
    batch2_b,
    batch2_c,
    batch2_d,
    batch2_e,
    batch3_a,
    batch3_b,
    batch3_c,
    batch3_d,
    batch3_e,
    batch4_a,
    batch4_b,
    batch4_c,
    batch4_d,
    batch4_e,
    batch4_f,
    batch4_g,
    batch4_h,
    batch4_i,
    batch4_j,
    batch5_a,
    batch5_b,
    batch5_c,
    batch5_d,
    batch5_e,
    batch5_f,
    batch5_g,
    batch5_h,
    batch5_i,
    batch5_j,
    batch6_a,
    batch6_b,
    batch6_c,
    batch6_d,
    batch6_e,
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

for _mod in (
    batch2_a, batch2_b, batch2_c, batch2_d, batch2_e,
    batch3_a, batch3_b, batch3_c, batch3_d, batch3_e,
    batch4_a, batch4_b, batch4_c, batch4_d, batch4_e,
    batch4_f, batch4_g, batch4_h, batch4_i, batch4_j,
    batch5_a, batch5_b, batch5_c, batch5_d, batch5_e,
    batch5_f, batch5_g, batch5_h, batch5_i, batch5_j,
    batch6_a, batch6_b, batch6_c, batch6_d, batch6_e,
):
    for _bid, _scenes in _mod.SCENES_BY_BOOK.items():
        assert _bid not in BOOKS_SCENES, f"Duplicate book id {_bid}"
        BOOKS_SCENES[_bid] = _scenes

EXPECTED_COUNTS = {
    # Batch 1 (11 books, 108 scenes)
    11: 11, 21: 12, 41: 14, 51: 11, 2: 9,
    61: 12, 71: 10, 81: 8, 91: 7, 101: 7, 111: 7,
    # Batch 2 (25 books, 203 scenes)
    121: 7, 131: 7, 141: 7, 151: 7, 161: 7,
    171: 7, 1: 9, 79: 8, 104: 7, 168: 7,
    8: 7, 22: 9, 6: 9, 28: 9, 12: 10,
    15: 9, 62: 11, 65: 8, 124: 7, 135: 7,
    74: 9, 60: 7, 55: 10, 53: 8, 59: 10,
    # Batch 3 (22 books, 203 scenes)
    54: 13, 33: 9, 40: 12, 92: 7,
    38: 9, 39: 7, 82: 9, 89: 10, 42: 8,
    49: 9, 86: 10, 10: 10, 83: 11,
    7: 7, 163: 7, 29: 7, 26: 7, 3: 10,
    14: 12, 23: 10, 32: 10, 43: 9,
    # Batch 4 Wave 1 (30 books, 255 scenes)
    4: 9, 13: 8, 24: 7, 34: 9, 44: 10, 112: 7,
    52: 12, 63: 12, 72: 10, 93: 7, 102: 7, 122: 7,
    84: 12, 132: 7, 142: 7, 152: 7, 162: 7, 172: 7,
    5: 9, 16: 9, 25: 10, 35: 7, 45: 10, 56: 9,
    64: 9, 73: 9, 85: 10, 94: 7, 103: 7, 113: 7,
    # Batch 4 Wave 2 (30 books, 251 scenes)
    123: 7, 133: 7, 143: 7, 153: 7, 164: 7, 173: 7, 9: 10,
    17: 9, 27: 9, 36: 9, 46: 12, 57: 10,
    66: 8, 75: 9, 87: 12, 95: 7, 105: 7, 114: 7,
    125: 7, 134: 7, 144: 7, 154: 7, 165: 7, 174: 7, 18: 9,
    30: 8, 37: 10, 47: 10, 58: 8, 67: 13,
    # Batch 5 Wave 1 (30 books, 228 scenes)
    90: 13, 107: 7, 126: 7, 145: 7, 159: 7, 179: 7,
    48: 10, 96: 7, 109: 7, 128: 7, 147: 7, 166: 7,
    68: 10, 97: 7, 110: 7, 129: 7, 148: 7, 167: 7,
    70: 10, 98: 7, 115: 7, 130: 7, 149: 7, 169: 7,
    78: 10, 99: 7, 116: 7, 136: 7, 150: 7, 170: 7,
    # Batch 5 Wave 2 (31 books, 233 scenes)
    80: 10, 100: 7, 117: 7, 137: 7, 155: 7, 175: 7,
    88: 10, 106: 7, 118: 7, 138: 7, 156: 7, 176: 7,
    19: 9, 76: 9, 119: 7, 139: 7, 157: 7, 177: 7,
    50: 9, 77: 9, 120: 7, 140: 7, 158: 7, 178: 7,
    20: 7, 69: 9, 108: 7, 127: 7, 146: 7, 160: 7, 180: 7,
    # Batch 6 (36 books, 252 scenes — +4 per core category 01..09)
    **{i: 7 for i in range(181, 217)},
}

assert len(BOOKS_SCENES) == 215, f"Expected 215 books, got {len(BOOKS_SCENES)}"
for bid, expected in EXPECTED_COUNTS.items():
    actual = len(BOOKS_SCENES[bid])
    assert actual == expected, f"Book {bid}: expected {expected} scenes, got {actual}"

TOTAL_SCENES = sum(EXPECTED_COUNTS.values())
assert TOTAL_SCENES == 1733, f"Expected 1733 scenes, got {TOTAL_SCENES}"
