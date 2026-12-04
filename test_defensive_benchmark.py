import unittest
from unittest.mock import patch, MagicMock
import json
from scorecard import score
from benchmark_review import review

class DefensiveTests(unittest.TestCase):
    def test_metrics(self):
        r=score(dict(true_positive=8,false_positive=2,true_negative=9,false_negative=1))
        self.assertAlmostEqual(r["accuracy"],.85)
        self.assertAlmostEqual(r["precision"],.8)
        self.assertAlmostEqual(r["recall"],8/9)
        self.assertAlmostEqual(r["false_positive_rate"],2/11)
    def test_empty(self):
        self.assertTrue(all(v is None for v in score(dict(true_positive=0,false_positive=0,true_negative=0,false_negative=0)).values()))
    def test_invalid(self):
        for v in (-1,True,1.5):
            with self.assertRaises(ValueError):
                score(dict(true_positive=v,false_positive=0,true_negative=0,false_negative=0))
    @patch("benchmark_review.urllib.request.urlopen")
    def test_mock_model(self, call):
        response=MagicMock()
        response.read.return_value=json.dumps({"message":{"content":"Synthetic review"}}).encode()
        call.return_value.__enter__.return_value=response
        self.assertEqual(review("test-model","Review metrics",{"true_positive":8}),"Synthetic review")
        self.assertEqual(call.call_args.args[0].full_url,"http://127.0.0.1:11434/api/chat")

if __name__=="__main__":
    unittest.main()
