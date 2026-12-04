import unittest
from commercial_pipeline import qualify

class CommercialTests(unittest.TestCase):
    def test_tiers_and_duplicates(self):
        base={"company":"Synthetic","source_url":"https://example.com/rfp","source_date":"2020-01-01","evidence":"Synthetic requirement","signal_type":"rfp","verified_budget_inr":20000000,"budget_evidence":"Synthetic budget"}
        self.assertEqual(len(qualify([base,base])),1)
        self.assertEqual(qualify([base])[0]["tier"],"verified_budget_review")
        self.assertEqual(qualify([{**base,"budget_evidence":""}])[0]["tier"],"direct_demand_unpriced")
        self.assertEqual(qualify([{**base,"signal_type":"funding"}])[0]["tier"],"growth_or_secondary")
        self.assertEqual(qualify([{**base,"source_url":"invalid"}]),[])
if __name__=="__main__":
    unittest.main()
