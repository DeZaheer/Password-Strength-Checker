# password_checker.py - Password Strength Evaluator

import re
import getpass

RULES = [
    ('At least 8 characters',
     lambda p: len(p) >= 8, 1),

    ('At least 12 characters',
     lambda p: len(p) >= 12, 1),

    ('At least 16 characters',
     lambda p: len(p) >= 16, 1),

    ('Contains lowercase letters (a-z)',
     lambda p: bool(re.search(r'[a-z]', p)), 1),

    ('Contains uppercase letters (A-Z)',
     lambda p: bool(re.search(r'[A-Z]', p)), 1),

    ('Contains digits (0-9)',
     lambda p: bool(re.search(r'\d', p)), 1),

    ('Contains special characters (!@#$...)',
     lambda p: bool(re.search(r'[^A-Za-z0-9]', p)), 2),

    ('No common sequences (123, abc, qwerty)',
     lambda p: not bool(re.search(
         r'(123|234|345|456|567|678|789|abc|bcd|qwerty|password|admin)',
         p.lower())), 1),
]

MAX_SCORE = sum(points for _, _, points in RULES)

def get_rating(score, max_score):
    ratio = score / max_score
    if ratio < 0.3:
        return 'VERY WEAK'
    elif ratio < 0.5:
        return 'WEAK'
    elif ratio < 0.7:
        return 'MODERATE'
    elif ratio < 0.9:
        return 'STRONG'
    else:
        return 'VERY STRONG'

def strength_bar(score, max_score, width=30):
    filled = int((score / max_score) * width)
    bar = '#' * filled + '-' * (width - filled)
    return f'[{bar}] {score}/{max_score}'

def check_password(password):
    passed = []
    failed = []
    score = 0

    for description, test, points in RULES:
        if test(password):
            passed.append((description, points))
            score += points
        else:
            failed.append((description, points))

    rating = get_rating(score, MAX_SCORE)

    print('\n' + '=' * 50)
    print('  PASSWORD STRENGTH REPORT')
    print('=' * 50)
    print(f'  Score  : {strength_bar(score, MAX_SCORE)}')
    print(f'  Rating : {rating}')
    print()

    if passed:
        print('  [+] PASSED:')
        for desc, pts in passed:
            print(f'      PASS  {desc} (+{pts} pt)')

    if failed:
        print()
        print('  [-] IMPROVE THESE:')
        for desc, pts in failed:
            print(f'      FAIL  {desc} (would add +{pts} pt)')

    print('=' * 50 + '\n')
    return score

if __name__ == '__main__':
    print('\n  PASSWORD STRENGTH CHECKER')
    print('  Type a password to evaluate it.\n')

    while True:
        password = getpass.getpass('  Enter password (or press Enter to quit): ')

        if not password:
            print('  Goodbye!')
            break

        check_password(password)