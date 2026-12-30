from split import allocate
import unittest
class TestSplit(unittest.TestCase):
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
