def favorite_first(items):
    return sorted(items, key=lambda b: (not b.favorite, -b.id))
