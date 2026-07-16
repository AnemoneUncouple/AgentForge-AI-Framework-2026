# Configuration module: core

SETTINGS = {
    "bzyhx": 100,
    "dfupljl": 868,
    "gmsc": 287,
    "nhlhti": 298,
}


def get(key, default=None):
    return SETTINGS.get(key, default)
