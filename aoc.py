#!/usr/bin/env python3

import argparse
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone

AOC_AUTH_KEY = 'AOC_AUTH'
AOC_GITHUB_REPO_KEY = 'AOC_GITHUB_REPO'
AOC_INPUT_FILE = 'input.txt'
DAY_DIR_PATTERN = r'.*(?:[/\\]\w+)+[/\\](\d{4})[/\\](\d{2})'
FIRST_YEAR = 2015
# puzzles unlock at midnight US Eastern time (UTC-5 in December)
AOC_TZ = timezone(timedelta(hours=-5))


def fail(*lines):
    print('error:', file=sys.stderr)
    for line in lines:
        print(f' {line}', file=sys.stderr)
    sys.exit(1)


def info(*args):
    print(*args, file=sys.stderr)


def get_aoc_root_dir():
    path = os.getcwd()

    while path != '/':
        if '.git' in os.listdir(path):
            return os.path.abspath(path)

        path = os.path.abspath(os.path.join(path, '..'))

    raise Exception("didn't find root folder")


def available_templates():
    templates_dir = os.path.join(get_aoc_root_dir(), '.templates')

    return sorted(
        entry for entry in os.listdir(templates_dir)
        if os.path.isdir(os.path.join(templates_dir, entry))
    )


def get_template_dir_for(lang):
    template_dir = os.path.join(get_aoc_root_dir(), '.templates', lang)

    if not os.path.isdir(template_dir):
        raise Exception(f"{template_dir} doesn't exists or isn't a valid directory")

    return template_dir


def get_year_and_day():
    match = re.match(DAY_DIR_PATTERN, os.getcwd())

    if not match:
        fail('the script works better when you are inside an aoc challenge folder')

    return int(match.group(1)), int(match.group(2))


def require_env(key, *help_lines):
    value = os.getenv(key)

    if value is None:
        fail(*help_lines)

    return value


# ---------------------------------------------------------------- commands

def cmd_open(args):
    import webbrowser

    year, day = get_year_and_day()
    webbrowser.open(f'https://adventofcode.com/{year}/day/{day}')


def cmd_getinput(args):
    import requests

    auth = require_env(
        AOC_AUTH_KEY,
        f"you don't have {AOC_AUTH_KEY} configured. Exiting...",
        "to configure you account, open the https://adventofcode.com logged in your account and:",
        " - search for a cookie 'session=[a-z0-9]+'",
        " - get the value of the 'session' cookie",
        f" - put it in the env vars of your system with the name {AOC_AUTH_KEY}",
        "done.",
    )
    repo = require_env(
        AOC_GITHUB_REPO_KEY,
        f"please, create an env var called '{AOC_GITHUB_REPO_KEY}' and put your git aoc repository",
        "it's sent trought the requests as the user agent",
    )

    input_file_path = os.path.join(os.getcwd(), AOC_INPUT_FILE)

    if os.path.exists(input_file_path) and not args.force:
        fail(
            'you seems to already have the input loaded locally',
            'do you really want to download it?',
            'use --force to download it anyway',
        )

    year, day = get_year_and_day()

    result = requests.get(
        f'https://adventofcode.com/{year}/day/{day}/input',
        headers={'User-Agent': repo},
        cookies={'session': auth},
        timeout=10,
    )

    if result.status_code != 200:
        print('Could not successfully load the input file due to status code', result.status_code)
        print('error:', result.text.strip())
        sys.exit(1)

    fd = os.open(input_file_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)

    with os.fdopen(fd, 'w', encoding='utf-8') as file:
        file.write(result.text)

    print('input saved successfully')


def copy_template(lang, destination_dir):
    template_dir = get_template_dir_for(lang)

    os.makedirs(destination_dir, exist_ok=True)

    for entry in os.listdir(template_dir):
        origin = os.path.join(template_dir, entry)
        destination = os.path.join(destination_dir, entry)

        if os.path.exists(destination):
            info(f'skipping {entry}...')
            continue

        info(f'copying {entry}...')

        if os.path.isdir(origin):
            shutil.copytree(origin, destination)
        else:
            shutil.copy(origin, destination)


def cmd_py(args):
    get_year_and_day()  # make sure we are inside a day folder
    copy_template('python', os.getcwd())


def days_in_year(year):
    # since 2025 the event has 12 days instead of 25
    return 25 if year < 2025 else 12


def last_event_year(now):
    return now.year if now.month == 12 else now.year - 1


def released_days(year, now):
    if year == now.year and now.month == 12:
        return min(days_in_year(year), now.day)

    return days_in_year(year)


def find_missing_day(root, year, now):
    for day in range(1, released_days(year, now) + 1):
        if not os.path.isdir(os.path.join(root, str(year), f'{day:02}')):
            return day

    return None


def cmd_next(args):
    now = datetime.now(AOC_TZ)
    last_year = last_event_year(now)
    root = get_aoc_root_dir()

    if args.year is not None and not FIRST_YEAR <= args.year <= last_year:
        fail(f'{args.year} is not a valid aoc year (from {FIRST_YEAR} to {last_year})')

    years = [args.year] if args.year is not None else range(FIRST_YEAR, last_year + 1)

    for year in years:
        day = find_missing_day(root, year, now)

        if day is not None:
            break
    else:
        if args.year is None:
            info(f'warning: every released day from {FIRST_YEAR} to {last_year} is already there')
        elif released_days(args.year, now) < days_in_year(args.year):
            info(f'warning: every released day of {args.year} is already there,'
                 ' wait for the next one to unlock')
        else:
            info(f'warning: {args.year} is already finished')

        sys.exit(1)

    day_dir = os.path.join(root, str(year), f'{day:02}', args.template)

    info(f'setting up {year} day {day:02} with the {args.template} template')
    copy_template(args.template, day_dir)

    print(os.path.abspath(day_dir))


# ---------------------------------------------------------------- cli

def build_parser():
    parser = argparse.ArgumentParser(
        description='Advent of Code helper. Run it inside a YEAR/DD folder.',
        epilog='run without a command to open the day in your browser',
    )
    parser.set_defaults(func=cmd_open)

    sub = parser.add_subparsers(title='commands', metavar='<command>')

    p = sub.add_parser('open', help='open the current day in your browser')
    p.set_defaults(func=cmd_open)

    p = sub.add_parser('getinput', help='download the current day input')
    p.add_argument(
        '--force',
        action='store_true',
        help=f'download again even if {AOC_INPUT_FILE} already exists',
    )
    p.set_defaults(func=cmd_getinput)

    p = sub.add_parser('py', help='generate a python boilerplate')
    p.set_defaults(func=cmd_py)

    p = sub.add_parser('next', help='set up the next missing day and print its path')
    p.add_argument(
        'year',
        nargs='?',
        type=int,
        help=f'only search this year (default: from {FIRST_YEAR} to the last event)',
    )
    p.add_argument(
        '--template',
        default='python',
        choices=available_templates(),
        help='template to copy into the day folder (default: %(default)s)',
    )
    p.set_defaults(func=cmd_next)

    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
