from split import allocate,unique_fields
import json
import unittest
class TestSplit(unittest.TestCase):
    def test_report_validation(self):
        day={'date':'2026-12-05','totalTokens':2}
        def run(data):
            return allocate(data,'2026-12','100')
        report={'projects':{'A':[day,dict(day,date='2026-11-30')],'B':[dict(day,totalTokens=1)]},'totals':{'totalTokens':5}}
        self.assertEqual(run(report),[('A',2,6667),('B',1,3333)])
        for bad in [dict(report,totals={'totalTokens':3}),{'projects':{'A':[dict(day,project='B')]}},{'projects':{' A':[day]}},{'projects':{'A':[dict(day,date='2026-11-31')]}}]:
            with self.assertRaises(ValueError):
                run(bad)
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}',object_pairs_hook=unique_fields)
    def test_split(self):
        items=lambda n:[{'date':'2026-12-01','totalTokens':n},{'date':'2026-11-01','totalTokens':9}]
        for n in range(1,200):
            r=allocate({'projects':{'x':items(n),'z':items(3)}},'2026-12','23.09')
            self.assertEqual(sum(i[-1] for i in r),2309)
            self.assertEqual(r[0][1],n)
        with self.assertRaises(ValueError):
            allocate({'projects':{'x':items(1)*2}},'2026-12','99')
        with self.assertRaises(ValueError):
            allocate({'projects':{'x':items(0)}},'2026-12','99')
if __name__=='__main__':
    unittest.main()
