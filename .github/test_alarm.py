"""The alarm rings when it should, and stays quiet when it should."""
import unittest

from alarm import decide

RED = "Alarm: Checks is not green on main"
DIRECT = "Alarm: 0123456789 reached main without a pull request"


def run(conclusion="success", event="push"):
    return {"WORKFLOW": "Checks", "CONCLUSION": conclusion, "EVENT": event, "SHA": "0123456789abcdef", "RUN_URL": "https://x.example/1"}


def issue(title, state="open"):
    return {"number": 7, "title": title, "state": state}


def short(actions):
    return [(action, number, title) for action, number, title, _ in actions]


class AlarmTests(unittest.TestCase):
    def test_all_is_well(self):
        self.assertEqual([], decide(run(), True, []))

    def test_a_red_run_opens_one_issue_and_not_a_second_one(self):
        self.assertEqual([("open", 0, RED)], short(decide(run("failure"), True, [])))
        self.assertEqual([("comment", 7, RED)], short(decide(run("failure"), True, [issue(RED)])))

    def test_a_closed_issue_does_not_hide_a_new_problem(self):
        self.assertEqual([("open", 0, RED)], short(decide(run("failure"), True, [issue(RED, "closed")])))

    def test_a_run_that_did_not_finish_is_not_green(self):
        for conclusion in ("cancelled", "timed_out", "startup_failure"):
            self.assertEqual([("open", 0, RED)], short(decide(run(conclusion), True, [])), conclusion)

    def test_green_again_closes_only_its_own_issue(self):
        self.assertEqual([("close", 7, RED)], short(decide(run(), True, [issue(RED)])))
        self.assertEqual([], decide(run(), True, [issue("Alarm: Weekly check is not green on main")]))

    def test_a_change_without_a_pull_request(self):
        self.assertEqual([("open", 0, DIRECT)], short(decide(run(), False, [])))
        self.assertEqual([], decide(run(), False, [issue(DIRECT, "closed")]))
        self.assertEqual([], decide(run(event="schedule"), False, []))


if __name__ == "__main__":
    unittest.main()
