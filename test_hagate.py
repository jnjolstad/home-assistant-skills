import unittest

import hagate
from hagate import GateRefused, classify, gate


class DefaultDenyTests(unittest.TestCase):
    def test_unknown_service_is_write(self):
        self.assertEqual(classify("light", "turn_on"), "write")
        self.assertEqual(classify("made_up", "does_not_exist"), "write")

    def test_non_string_input_is_write(self):
        self.assertEqual(classify(None, "get_forecasts"), "write")
        self.assertEqual(classify("weather", None), "write")
        self.assertEqual(classify(123, 456), "write")

    def test_near_miss_of_read_service_is_write(self):
        self.assertEqual(classify("weather", "get_forecast"), "write")
        self.assertEqual(classify("weather ", "get_forecasts"), "write")
        self.assertEqual(classify("get_forecasts", "weather"), "write")

    def test_domain_read_does_not_leak_to_other_services(self):
        self.assertEqual(classify("weather", "set_forecast"), "write")


class ReadAllowlistTests(unittest.TestCase):
    def test_allowlisted_reads_classify_as_read(self):
        for domain, service in sorted(hagate.READ_ALLOWLIST):
            with self.subTest(domain=domain, service=service):
                self.assertEqual(classify(domain, service), "read")

    def test_allowlist_contains_expected_entries(self):
        self.assertIn(("weather", "get_forecasts"), hagate.READ_ALLOWLIST)
        self.assertIn(("calendar", "get_events"), hagate.READ_ALLOWLIST)
        self.assertIn(("todo", "get_items"), hagate.READ_ALLOWLIST)


class PhysicalDeviceWriteTests(unittest.TestCase):
    """Lock, unlock, alarm, garage and cover services must all be write."""

    CASES = [
        ("lock", "lock"),
        ("lock", "unlock"),
        ("lock", "open"),
        ("alarm_control_panel", "alarm_disarm"),
        ("alarm_control_panel", "alarm_arm_away"),
        ("alarm_control_panel", "alarm_trigger"),
        ("cover", "open_cover"),
        ("cover", "close_cover"),
        ("cover", "toggle"),
        ("cover", "set_cover_position"),
        ("garage_door", "open"),
        ("garage_door", "close"),
    ]

    def test_physical_device_services_are_write(self):
        for domain, service in self.CASES:
            with self.subTest(domain=domain, service=service):
                self.assertEqual(classify(domain, service), "write")

    def test_physical_device_calls_refused_without_approval(self):
        for domain, service in self.CASES:
            with self.subTest(domain=domain, service=service):
                with self.assertRaises(GateRefused):
                    gate(domain, service, False)


class GateTests(unittest.TestCase):
    def test_read_permitted_without_approval(self):
        self.assertTrue(gate("weather", "get_forecasts", False))
        self.assertTrue(gate("weather", "get_forecasts", None))

    def test_write_refused_when_not_approved(self):
        with self.assertRaises(GateRefused):
            gate("lock", "unlock", False)

    def test_write_refused_for_non_true_approval(self):
        for approved in (None, 1, "yes", "True", [], {}):
            with self.subTest(approved=approved):
                with self.assertRaises(GateRefused):
                    gate("lock", "unlock", approved)

    def test_write_permitted_only_with_true(self):
        self.assertTrue(gate("lock", "unlock", True))

    def test_unknown_service_refused_without_approval(self):
        with self.assertRaises(GateRefused):
            gate("unknown", "thing", False)

    def test_refusal_is_permission_error(self):
        with self.assertRaises(PermissionError):
            gate("alarm_control_panel", "alarm_disarm", False)


if __name__ == "__main__":
    unittest.main()
