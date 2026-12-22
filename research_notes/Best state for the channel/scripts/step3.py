"""Step 3: ten states, ten more searches each, newest first, written before any of these pages was read."""
MONTH, WEEK = 'CAISBggEEAEYAg==', 'CAISBggDEAEYAg=='
CITY = {'Minnesota': ('minneapolis', 'duluth'), 'Mississippi': ('jackson', 'gulf coast'), 'Alabama': ('birmingham', 'mobile'), 'Oregon': ('portland', 'eastern oregon'), 'Arizona': ('phoenix', 'tucson'), 'Illinois': ('chicago', 'southern illinois'), 'Wisconsin': ('milwaukee', 'northwoods'), 'Louisiana': ('baton rouge', 'shreveport'), 'Iowa': ('cedar rapids', 'dubuque'), 'Missouri': ('kansas city', 'ozarks')}
SEARCHES = {s: [(f'{s} towns locals', MONTH), (f'forgotten {s}', MONTH), (f'{s} snobbiest towns', MONTH), (f'{s} forbidden places', MONTH), (f'why nobody visits {s}', MONTH), (f'{s} supper clubs diners steakhouses', MONTH),
                (f'{s} towns frozen in time', MONTH), (f'{s} {a} secrets', MONTH), (f'{b} {s} towns', MONTH), (f'best places to live in {s}', WEEK)] for s, (a, b) in CITY.items()}
