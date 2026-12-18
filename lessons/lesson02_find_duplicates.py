def find_duplicates(test_ids):
    seen = set()
    reported = set()
    result = []

    for test_id in test_ids:
        if test_id in seen:
            if test_id not in reported:
                result.append(test_id)
                reported.add(test_id)
        else:
            seen.add(test_id)

    return result