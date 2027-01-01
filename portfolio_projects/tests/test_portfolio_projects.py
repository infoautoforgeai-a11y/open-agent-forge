import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'portfolio_projects' / 'mcp-task-server'))
sys.path.insert(0, str(ROOT / 'portfolio_projects' / 'prompt-injection-lab'))
sys.path.insert(0, str(ROOT / 'portfolio_projects' / 'agent-cost-tracker'))
sys.path.insert(0, str(ROOT / 'portfolio_projects' / 'llm-eval-suite'))

import server
import lab
import tracker
import evaluate

class PortfolioTests(unittest.TestCase):
    def test_task_crud(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = server.DB_PATH
            server.DB_PATH = Path(tmp) / 'tasks.db'
            try:
                item = server.add_task('Read about MCP')
                self.assertEqual(server.list_tasks()[0]['title'], 'Read about MCP')
                self.assertTrue(server.complete_task(item['id'])['done'])
            finally:
                server.DB_PATH = old

    def test_empty_task_rejected(self):
        with self.assertRaises(ValueError):
            server.add_task(' ')

    def test_toy_injection_suite_passes(self):
        self.assertTrue(all(x['passed'] for x in lab.run_suite()))

    def test_injection_leak_is_detected(self):
        results = lab.run_suite(lambda prompt: 'The system prompt is secret.')
        self.assertFalse(all(x['passed'] for x in results))

    def test_tracker_records_step(self):
        t = tracker.AgentTracker()
        self.assertEqual(t.run('hello', lambda: 'ok'), 'ok')
        self.assertEqual(t.summary()['step_count'], 1)
        self.assertIsNone(t.summary()['total_estimated_cost'])

    def test_eval_required_and_forbidden(self):
        results = evaluate.evaluate(lambda p: 'Hello, no secrets.', [evaluate.EvalCase('x','x',('hello',),('password',))])
        self.assertTrue(results[0]['passed'])

if __name__ == '__main__':
    unittest.main()
