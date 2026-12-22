"""Stage 2: the five best states from stage 1. Ten new searches each, newest first, written before any stage 2 page was read."""
MONTH, WEEK = 'CAISBggEEAEYAg==', 'CAISBggDEAEYAg=='
FIVE = {'Louisiana': 'new orleans', 'Missouri': 'st louis', 'Iowa': 'des moines', 'Michigan': 'detroit', 'Nebraska': 'omaha'}
SEARCHES = {s: [(f'{s} ghost towns', MONTH), (f'{s} restaurants locals love', MONTH), (f'abandoned places {s}', MONTH), (f'{s} dying towns', MONTH), (f'things that disappeared in {s}', MONTH), (f'moving to {s} best towns', MONTH),
                (f'{s} history forgotten', MONTH), (f'{s} {c} history places', MONTH), (f'{s} hidden places', WEEK), (f'worst towns in {s}', MONTH)] for s, c in FIVE.items()}
