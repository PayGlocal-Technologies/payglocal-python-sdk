from unittest import TestCase

import pem_file_helper
from tests import MERCHANT_KEY, PAYGLOCAL_KEY


class TestPemFileHelper(TestCase):

    pem = pem_file_helper.PemFileHelper()

    def assert_same_key(self, actual, expected, private_key):
        self.assertEqual(actual.has_private, private_key)
        self.assertEqual(actual.export(private_key=private_key, as_dict=True),
                         self.reload(expected, private_key).export(private_key=private_key, as_dict=True))

    @staticmethod
    def reload(key, private_key):
        # Keys loaded from PEM carry a kid derived from the thumbprint, generated ones do not
        password = {'password': None} if private_key else {}
        return pem_file_helper.jwk.JWK.from_pem(key.export_to_pem(private_key=private_key, **password))

    def test_set_private_key_from_pem_file(self):
        self.assert_same_key(self.pem.set_private_key_from_pem_file(), MERCHANT_KEY, private_key=True)

    def test_set_public_key_from_pem_file(self):
        self.assert_same_key(self.pem.set_public_key_from_pem_file(), PAYGLOCAL_KEY, private_key=False)

    def test_get_public_key(self):
        self.assert_same_key(self.pem.get_public_key(), PAYGLOCAL_KEY, private_key=False)

    def test_get_private_key(self):
        self.assert_same_key(self.pem.get_private_key(), MERCHANT_KEY, private_key=True)
