"""Regression checks for both CSV overlap CLIs; use synthetic temporary data."""
import csv
import json
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
import io
from types import SimpleNamespace
import check_split_overlap
import check_composite_overlap
import tempfile
import unittest



class OverlapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def csv_file(self, filename, rows):
        path = self.root / filename
        with path.open('w', encoding='utf-8-sig', newline='') as f:
            csv.writer(f).writerows(rows)
        return path

    def run_cli(self, script, keys, *files):
        args = []
        for key in keys:
            args.extend(['--key', key])
        args.extend(str(p) for p in files)
        module = {"check_split_overlap.py": check_split_overlap,
                  "check_composite_overlap.py": check_composite_overlap}[script]
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            try:
                code = module.main(args)
            except SystemExit as exc:
                code = exc.code
        return SimpleNamespace(returncode=code, stdout=stdout.getvalue(), stderr=stderr.getvalue())

    def test_single_key_original_contract(self):
        a = self.csv_file('a.csv', [['id'], ['0001'], ['0001'], ['abc']])
        b = self.csv_file('b.csv', [['id'], ['1'], ['ABC']])
        p = self.run_cli('check_split_overlap.py', ['id'], a, b)
        self.assertEqual(p.returncode, 0, p.stderr)
        result = json.loads(p.stdout)
        self.assertFalse(result['overlap'])
        self.assertEqual(result['splits'][0]['duplicate_rows'], 1)
        self.assertNotIn('0001', p.stdout)

    def test_single_overlap(self):
        a = self.csv_file('a.csv', [['id'], ['private-id']])
        b = self.csv_file('b.csv', [['id'], ['private-id']])
        p = self.run_cli('check_split_overlap.py', ['id'], a, b)
        self.assertEqual(p.returncode, 1)
        self.assertEqual(json.loads(p.stdout)['pairs'][0]['shared_keys'], 1)
        self.assertNotIn('private-id', p.stdout + p.stderr)

    def test_composite_no_concatenation_collision(self):
        a = self.csv_file('a.csv', [['site', 'id'], ['ab', 'c']])
        b = self.csv_file('b.csv', [['id', 'site'], ['bc', 'a']])
        p = self.run_cli('check_composite_overlap.py', ['site', 'id'], a, b)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertFalse(json.loads(p.stdout)['overlap'])

    def test_composite_overlap_and_quoted_unicode(self):
        a = self.csv_file('中文 a.csv', [['site', 'id'], ['A,site', 'x\ny'], ['A,site', 'x\ny']])
        b = self.csv_file('b.csv', [['id', 'site'], ['x\ny', 'A,site']])
        c = self.csv_file('c.csv', [['site', 'id'], ['B', 'x\ny']])
        p = self.run_cli('check_composite_overlap.py', ['site', 'id'], a, b, c)
        self.assertEqual(p.returncode, 1, p.stderr)
        result = json.loads(p.stdout)
        self.assertEqual([v['shared_keys'] for v in result['pairs']], [1, 0, 0])
        self.assertEqual(result['splits'][0]['duplicate_rows'], 1)
        self.assertNotIn('A,site', p.stdout + p.stderr)

    def test_same_file_rejected(self):
        a = self.csv_file('a.csv', [['id'], ['1']])
        for script in ('check_split_overlap.py', 'check_composite_overlap.py'):
            with self.subTest(script=script):
                p = self.run_cli(script, ['id'], a, a)
                self.assertEqual(p.returncode, 2)
                self.assertEqual(p.stdout, '')

    def test_invalid_inputs(self):
        a = self.csv_file('a.csv', [['id'], ['1']])
        invalid = [
            [['id'], ['   ']], [['id', 'id'], ['1', '2']],
            [['other'], ['1']], [['id']], [['id'], ['1', 'extra']],
            [['id', ''], ['1', '2']],
        ]
        for i, rows in enumerate(invalid):
            b = self.csv_file(f'invalid{i}.csv', rows)
            for script in ('check_split_overlap.py', 'check_composite_overlap.py'):
                with self.subTest(script=script, rows=rows):
                    p = self.run_cli(script, ['id'], a, b)
                    self.assertEqual(p.returncode, 2)
                    self.assertEqual(p.stdout, '')

    def test_invalid_utf8_and_malformed_csv(self):
        a = self.csv_file('a.csv', [['id'], ['1']])
        for data in (b'id\n\xff\n', b'id\n"unclosed\n'):
            b = self.root / 'invalid.csv'
            b.write_bytes(data)
            for script in ('check_split_overlap.py', 'check_composite_overlap.py'):
                with self.subTest(script=script, data=data):
                    p = self.run_cli(script, ['id'], a, b)
                    self.assertEqual(p.returncode, 2)
                    self.assertEqual(p.stdout, '')
                    self.assertNotIn('unclosed', p.stderr)

    def test_blank_composite_component(self):
        a = self.csv_file('a.csv', [['site', 'id'], ['A', '1']])
        b = self.csv_file('b.csv', [['site', 'id'], ['B', '']])
        p = self.run_cli('check_composite_overlap.py', ['site', 'id'], a, b)
        self.assertEqual(p.returncode, 2)
        self.assertIn('blank key component', p.stderr)

    def test_repeated_key_argument_rejected(self):
        a = self.csv_file('a.csv', [['id'], ['1']])
        b = self.csv_file('b.csv', [['id'], ['2']])
        p = self.run_cli('check_composite_overlap.py', ['id', 'id'], a, b)
        self.assertEqual(p.returncode, 2)


if __name__ == '__main__':
    unittest.main()
