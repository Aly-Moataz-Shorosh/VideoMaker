"""registry of the shorts v2 layouts: @short(n, slug, title) -> SHORTS[n] = (slug, title, fn)"""
SHORTS = {}
def short(n, slug, title):
    def deco(fn): SHORTS[n] = (slug, title, fn); return fn
    return deco
