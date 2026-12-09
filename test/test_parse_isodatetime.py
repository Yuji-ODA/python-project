import datetime
import re
import time
import unittest


class ParseIsoDatetimeTest(unittest.TestCase):
    def test_parse_iso(self):

        given = '2026-12-09T11:21:39.321659'

        actual = parse_iso_datetime(given)

        print(actual.isoformat())

        self.assertTrue(actual)


def parse_iso_datetime(iso: str, default_offset: int = -time.timezone // 3600) -> datetime.datetime:
    iso_pattern = (
        r'([12]\d{3})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])' # date
        'T'
        r'(2[0-3]|[01][0-9]):?([0-5][0-9]):?([0-5][0-9])(?:.(\d{,6}))?' # time
        r'(Z|[+-](?:2[0-3]|[01][0-9])(?::?[0-5][0-9])?)?' # zone
    )

    matched = re.fullmatch(iso_pattern, iso)
    if matched is None:
        raise ValueError('invalid ISO format')

    zone = matched.group(len(matched.groups()))
    parsed = datetime.datetime.fromisoformat(iso.replace('Z', '+00:00'))
    return parsed if zone else parsed.astimezone(datetime.timezone(datetime.timedelta(hours=default_offset)))


if __name__ == '__main__':
    unittest.main()