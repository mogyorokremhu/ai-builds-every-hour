"""Rate-limit simulation."""
import unittest

from chatbot.ratelimit_sim import expected_allowed, simulate_spam


class RateLimitSimTests(unittest.TestCase):
    def test_matches_closed_form(self):
        r = simulate_spam(3, 10, "user", users=1, interval=1, duration=60)
        self.assertEqual(r.allowed, expected_allowed(3, 10, 1, 60))
        self.assertEqual(r.allowed + r.blocked, r.sent)

    def test_user_bucket_scales_with_users(self):
        one = simulate_spam(3, 10, "user", users=1)
        three = simulate_spam(3, 10, "user", users=3)
        self.assertEqual(three.allowed, one.allowed * 3)

    def test_shared_buckets_do_not_scale(self):
        one = simulate_spam(3, 10, "global", users=1)
        many = simulate_spam(3, 10, "global", users=4)
        self.assertEqual(one.allowed, many.allowed)
        self.assertGreater(many.block_ratio, one.block_ratio)

    def test_channel_bucket_splits_by_channel(self):
        same = simulate_spam(2, 10, "channel", users=3, same_channel=True)
        split = simulate_spam(2, 10, "channel", users=3, same_channel=False)
        self.assertEqual(split.allowed, same.allowed * 3)

    def test_slow_sender_never_blocked(self):
        r = simulate_spam(1, 5, "user", interval=6, duration=60)
        self.assertEqual(r.blocked, 0)

    def test_retry_after_bounded_by_window(self):
        r = simulate_spam(2, 8, "user", duration=40)
        self.assertGreater(r.max_retry_after, 0)
        self.assertLessEqual(r.max_retry_after, 8)

    def test_bad_args(self):
        with self.assertRaises(ValueError):
            simulate_spam(0, 10)
        with self.assertRaises(ValueError):
            expected_allowed(1, 5, 0, 10)

    def test_summary(self):
        self.assertIn("blocked", simulate_spam().summary())


if __name__ == "__main__":
    unittest.main()
