def assess(owner, audience, allowed):
    if not owner or audience is None or allowed is None:
        return 'review'
    return 'hold' if set(audience) - set(allowed) else 'ready'

cases = [('owned', 'owner-A', ['pilot'], ['pilot'], 'ready'),
         ('overshared', 'owner-A', ['pilot','all-staff'], ['pilot'], 'hold'),
         ('unknown membership', 'owner-A', None, ['pilot'], 'review'),
         ('no owner', '', [], ['pilot'], 'review')]
for name, owner, audience, allowed, expected in cases:
    actual = assess(owner, audience, allowed)
    assert actual == expected, (name, actual)
    print(name, actual)
