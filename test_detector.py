from detector import find_attacks


def test_attack_is_found():
    lines = [f"2026-01-05 09:00:0{i} FAILED user=admin ip=203.0.113.5" for i in range(5)]
    assert len(find_attacks(lines)) == 1


def test_one_typo_is_ignored():
    lines = ["2026-01-05 09:00:00 FAILED user=maria ip=198.51.100.7"]
    assert find_attacks(lines) == [] 