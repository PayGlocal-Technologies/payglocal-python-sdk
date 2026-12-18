"""
Test setup: generates throwaway RSA keys in a temporary folder and points the config at them,
so that no key files have to be stored in the repository.

This runs before any test module is imported, because PemFileHelper and JwtHelper read the
config when they are imported.
"""
import atexit
import os
import shutil
import tempfile

from jwcrypto import jwk

from properties_reader import PropertiesFile

PRIVATE_KEY_KID = 'test-private-key-kid'
PUBLIC_KEY_KID = 'test-public-key-kid'

MERCHANT_KEY = jwk.JWK.generate(kty='RSA', size=2048)
PAYGLOCAL_KEY = jwk.JWK.generate(kty='RSA', size=2048)

_key_dir = tempfile.mkdtemp(prefix='payglocal-sdk-test-')
atexit.register(shutil.rmtree, _key_dir, ignore_errors=True)

PRIVATE_KEY_PATH = os.path.join(_key_dir, 'privatekey.pem')
PUBLIC_KEY_PATH = os.path.join(_key_dir, 'publickey.pem')

with open(PRIVATE_KEY_PATH, 'wb') as f:
    f.write(MERCHANT_KEY.export_to_pem(private_key=True, password=None))
with open(PUBLIC_KEY_PATH, 'wb') as f:
    f.write(PAYGLOCAL_KEY.export_to_pem())

for _name, _value in {
    'glocalMerchant.privateKey.pemFilelLocation': PRIVATE_KEY_PATH,
    'glocalMerchant.privateKey.kid': PRIVATE_KEY_KID,
    'glocal.publicKey.pemFileLocation': PUBLIC_KEY_PATH,
    'glocal.publicKey.kid': PUBLIC_KEY_KID,
}.items():
    PropertiesFile.config.set('Properties', _name, _value)
