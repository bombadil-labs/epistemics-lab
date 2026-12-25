import unittest
from ghost.replay import census, rates, inside
try:
    import duckdb
except ImportError:
    duckdb=None

class Lab(unittest.TestCase):
    def test_trace(self):
        self.assertEqual(census(),(67,51,9))
        square=[(0,0),(10,0),(10,10),(0,10)]
        self.assertTrue(inside(4,4,square))
        self.assertFalse(inside(14,4,square))

    def test_bins(self):
        rows=list(rates())
        self.assertEqual(len(rows),15)
        self.assertEqual(rows[3],(1965,259,3612314,71.70))
        self.assertEqual(rows[-1],(2020,1329,52459363,25.33))

    def test_variants(self):
        from ghost.variants import PAIRS, rates as variant
        for name in PAIRS:
            rows=variant(name)
            self.assertEqual(max(rows,key=lambda r:r[3])[0],1965)
            self.assertTrue(.34<=rows[-1][3]/rows[3][3]<.385)
        self.assertEqual(variant('noun_en')[3][1],201)

    @unittest.skipUnless(duckdb,'optional DuckDB')
    def test_synthetic(self):
        from commons.study import stats
        with duckdb.connect() as db:
            db.execute("""create table posts as select i as account_id, DATE '2022-03-01' as created_at,
            'CYBERNETICS feedback-loop complex systems' as full_text, NULL::INTEGER as retweeted_tweet_id
            from range(20) x(i)""")
            db.execute("""insert into posts values (0,'2020-01-01','cybernetics systems thinking',NULL),
            (1,'1992-01-01','cybernetics',NULL),(2,'2026-01-01','cybernetics',NULL),
            (3,'2021-01-01','RT @x cybernetics',NULL),(4,'2021-01-01','cybernetics',4),
            (5,'2021-01-01','cyberneticsXYZ',NULL)""")
            r=stats(db)
            self.assertEqual((r['pre_2006_rows'],r['eligible_posts']),(1,22))
            self.assertEqual(r['terms']['cybernetics'],dict(posts=21,accounts=20,repeat_accounts=None))
            self.assertEqual(r['terms']['feedback loops']['posts'],20)
            self.assertNotIn('systems thinking',r['terms'])
