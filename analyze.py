import json
from collections import Counter

with open('data/amsterdam.geojson', 'r', encoding='utf-8') as f:
    data = json.load(f)

features = data['features']

print('=== BASIC INFO ===')
print('Type:', data['type'])
print('Total Features:', len(features))


# ── GEOMETRY TYPES ──
geom_types = Counter(f['geometry']['type'] for f in features)

print('\n=== GEOMETRY TYPES ===')
for k, v in geom_types.most_common():
    print(f'{k:<15} {v}')


# ── PROPERTY KEYS ──
prop_keys = set()
for f in features:
    prop_keys.update(f['properties'].keys())

print('\n=== PROPERTY KEYS ===')
print(sorted(prop_keys))


# ── CLASSIFICATION (MATCH FRONTEND) ──
def classify(p):
    if p.get('waterway'): return 'waterway'
    if p.get('highway'): return 'highway'
    if p.get('building'): return 'building'
    if p.get('railway'): return 'railway'
    if p.get('landuse'): return 'landuse'
    if p.get('leisure'): return 'leisure'
    if p.get('amenity'): return 'amenity'
    return 'other'

category_counts = Counter()

for f in features:
    category_counts[classify(f['properties'])] += 1

print('\n=== CATEGORY DISTRIBUTION ===')
for k, v in category_counts.most_common():
    print(f'{k:<10} {v}')


# ── TOP AMENITY ──
amenities = Counter(
    f['properties'].get('amenity')
    for f in features
    if f['properties'].get('amenity')
)

print('\n=== TOP AMENITIES ===')
for k, v in amenities.most_common(10):
    print(f'{k:<20} {v}')


# ── SAMPLE DATA (CLEAN) ──
def sample_features(key, limit=3):
    result = []
    for f in features:
        p = f['properties']
        if p.get(key):
            result.append({
                'name': p.get('name'),
                key: p.get(key)
            })
        if len(result) >= limit:
            break
    return result


print('\n=== SAMPLE (amenity) ===')
for s in sample_features('amenity'):
    print(s)

print('\n=== SAMPLE (waterway) ===')
for s in sample_features('waterway'):
    print(s)

print('\n=== SAMPLE (building) ===')
for s in sample_features('building'):
    print(s)