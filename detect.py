def describe_change(old, prices):
    """Text for the public changes feed, or None when nothing worth publishing changed.

    Only price-figure changes are published. A changed page hash alone is not: it fires on
    star counts, dates and A/B markup, which filled the feed with noise.
    """
    if old and old.get('prices') != prices:
        return 'pricing figures changed: ' + ', '.join(prices)
    return None
