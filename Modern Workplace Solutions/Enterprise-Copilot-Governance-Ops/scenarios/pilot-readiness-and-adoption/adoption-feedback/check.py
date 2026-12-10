def report(eligible, events):
    if not eligible:
        return None
    active = {user for user, kind in events if user in eligible and kind == 'used'}
    return len(active), len(eligible), round(100*len(active)/len(eligible), 1)
cases = [('repeat use', {'a','b'}, [('a','used'),('a','used')], (1,2,50.0)),
         ('outside cohort', {'a','b'}, [('c','used')], (0,2,0.0)),
         ('feedback only', {'a'}, [('a','feedback')], (0,1,0.0)),
         ('no baseline', set(), [], None)]
for name, cohort, events, expected in cases:
    actual = report(cohort, events)
    assert actual == expected, (name, actual)
    print(name, actual)
