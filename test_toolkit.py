import unittest
from prompts import TASKS, build_prompt, few_shot
from toolkit import run_task, parse_sentiment_json, valid_label

class ToolkitTests(unittest.TestCase):
    def test_all_templates(self):
        for task in TASKS:
            self.assertIn("sample", build_prompt(task, "sample"))
    def test_unknown_task(self):
        with self.assertRaises(ValueError):
            build_prompt("other", "example")
    def test_blank_input(self):
        with self.assertRaises(ValueError):
            build_prompt("email", "   ")
    def test_few_shot(self):
        prompt = few_shot("I enjoyed it")
        self.assertIn("Sentiment: positive", prompt)
        self.assertIn("I enjoyed it", prompt)
    def test_valid_json(self):
        self.assertEqual(parse_sentiment_json('{"sentiment":"positive"}'), {"sentiment":"positive"})
    def test_bad_json_and_schema(self):
        for raw in ["not JSON", '[]', '{"sentiment":"happy"}', '{"sentiment": []}', '{"sentiment":"neutral","extra":1}']:
            self.assertIsNone(parse_sentiment_json(raw))
    def test_label_validation(self):
        self.assertEqual(valid_label("Positive."), "positive")
        self.assertIsNone(valid_label("positive or negative"))
    def test_workflow(self):
        self.assertEqual(run_task("email", "meeting", lambda p: "Draft")["output"], "Draft")
    def test_classify_valid_json(self):
        result = run_task("classify", "love it", lambda p: '{"sentiment":"positive"}')
        self.assertEqual(result["status"], "model_json_valid")
    def test_classify_fallback(self):
        outputs = iter(["bad JSON", "negative"])
        result = run_task("classify", "bad", lambda p: next(outputs))
        self.assertEqual(result["status"], "python_serialized_model_label")
        self.assertEqual(result["output"], {"sentiment":"negative"})
    def test_classify_failure(self):
        result = run_task("classify", "mixed", lambda p: "unclear")
        self.assertEqual(result["status"], "validation_failed")
        self.assertIsNone(result["output"])

if __name__ == "__main__":
    unittest.main()
