
import unittest

from concurrent.futures import ThreadPoolExecutor

from permissions import TicketCreationPermission


class TestTicketCreationPermission(unittest.TestCase):

    def test_unauthorized(self):

        permission = TicketCreationPermission(False)

        self.assertFalse(permission.consume())

    def test_authorized(self):

        permission = TicketCreationPermission(True)

        self.assertTrue(permission.consume())

    def test_single_consumption(self):

        permission = TicketCreationPermission(True)

        self.assertTrue(permission.consume())
        self.assertFalse(permission.consume())

    def test_concurrent_consumption(self):

        permission = TicketCreationPermission(True)

        with ThreadPoolExecutor(max_workers=10) as executor:

            results = list(
                executor.map(
                    lambda _: permission.consume(),
                    range(100)
                )
            )

        self.assertEqual(results.count(True), 1)
        self.assertEqual(results.count(False), 99)


if __name__ == "__main__":

    unittest.main()
