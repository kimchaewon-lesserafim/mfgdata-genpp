#!/bin/env python3

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding as asymmetricPadding
from cryptography.exceptions import InvalidSignature

import base64
import os
import re

import fdt
from pylint import epylint

import genpp

_DTB_VERSION = 17
_PRIVATE_KEY = b'''-----BEGIN ENCRYPTED PRIVATE KEY-----
MIIFLTBXBgkqhkiG9w0BBQ0wSjApBgkqhkiG9w0BBQwwHAQIV6s9ZhopyNMCAggA
MAwGCCqGSIb3DQIJBQAwHQYJYIZIAWUDBAEqBBBdyPNbDJUl/tvM+Qca3eP9BIIE
0FD9q1mu9PZL+IY+BNZwvLq1CYXCoVaaI+iQEixQYEZF8Ke3JPQEYqGBPrI6xAOx
ymmwFZXxPhZFAbdENsHSVZLaK2rfO+W3hmn/deXtZd2O2475V6qXJPTpo6K9afhv
dlsI37ZNkxuDlX7ko+SAQmtWCfv69DVqeeYvaIZ6HMvNHzAOPwFgOX7+9ISgqdtr
C9hwVyjcNOOtdg+7V4XKXnHXTcRt7f8Qaom2lM93VG69wiJlY8Kab7Yp3AykmkuD
pLjNnk4G+n9fB4Uu5JA/Aw710YP1CFXM7n045tKteanE2ixCkFJiEb3X2CnBT/lH
VR89Vdzi7xrCos0T1nhWhcCGxO9vY2bK6jQ2czyt2wJCSBqdjhU5rZ/RbYryt++e
aoPN78S/vG/etd21W+GwFgNLcUD1s4zXGz66z3vtz2B+tJKjRscsxpmosZdo7PVK
MxEA7cdaawwk5CMsm3wP2KtxMulkIOVR4ZdD8lGPXc+eo7CyEQmH+fSgnPTJqa76
dcZDRcO1Eey5xHUth43QxuDeo6KHj/jBL/O6V8bdJlkN3eyvTreDfCkod7jvsKDj
4jJCn8Ut86UBNzgkLr0OX0TY1RzdKNg8hpbnBpsFHEJwfis/NcpyMXO7kLblU0cv
mO/F472dpp+sqzjbB4aYRZ3XmaZ7Qo84bQ/uHZr/vf0U9rST6BTNwMeb4NN9IBGi
yQZIfSX0rCimaEjx7XGGCKtKsWK3ZaOkTPUv1vytFKVXdO8M1OaUEHilzIVFd1qf
LXpPncj1Wt2cfo136K/SHzl4S4pG5Cdu5D9KK2Wq8ap5GOKnzOGk+NOACyqNbw2J
yx6yDzMNZKR7UgP1vF92DB08eD7w/CyFQDz0d5JT288HF9N8d8NieSTdYTAIXLYp
OU2pNnThsLpWmp8WsNUGub2CbTJ2YBEN5KHeMvniS6Da6rQCKlyZ3QgAh0IjxA90
AXyf79rFQUHMw64JKO7KEAz6B3I0Cih3WbNu6PQn6u5z230gGpKYINogrmDZCxZA
CRjcAEqIUq3Tev7eIfl6KTTWuFIQovaD/cZKDytVeZNYnPZ2tr1vg1O32qIwKoU3
dwMeIWcjb6TWhLqgT2pscmQ7AWH+XGOou4zcdmKp9k8O7DBpF2AV2DXr3/5r4pkI
+f+uG+DmhMH5bB372bcIX/vC5UYh0oA/gPD6CWvGg1PtzPGrLizy0qoq+0KfUIkl
nVV7PrQBcNQVABJLirV61yjJ8Uy7GOK6RRALk/k+HYTNxGKcLqSQjs/wL0I+/EAB
soBiJ3SCEW1p7hmlMtdBLCT9x55rrYC2pxP3MPUwfEUde7NGLehmuBS/12IZ6LIv
xyIIws3to3mVVDM1rZidKCK/fhVdqJ5C+Fk5Zl3RUBafrmGn9mFtJg1YbNrPuRUW
XgDuEA0Z+WZL8VX44jvYJuWGoCOY8cOKE3RQcl6yq5AEzGLojZLpAW0qYkxmPqCP
rGPR/X/O2xWR676pCC8+nsfxa/Q5GNh02XS/5/BCUA01O47mDE9fpRoNuDpy0/bf
bhqA8ljIvJPu7i5HvXT8FS8EDtzVt2cdLUsl01xTD+ET6Ja+uF/S8zgqJ1wnvxWW
h+OEkKnN7k8BFHi8rqEcurD+1/GquhfZ8i/1VQ2gLpd4
-----END ENCRYPTED PRIVATE KEY-----
'''
_PRIVATE_KEY_NOPASSWORD = b'''-----BEGIN PRIVATE KEY-----
MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQCoTAudAtddKreZ
ol3vDgWdoV6RP3gItj3f2xLyP8PNpvmHsvGmYduQ+9e3oCJX6KI+BZ0nhvHhMVxw
1vdUPVHb5enom1kudaeb3xIOEOXxxQ9lgzSrkyCd92HrumEK6h6FlS4gLLmF2n0r
Acp72WIl4ZuoTyqLY/M40heMc8ZrF9XStf0OPT2hOP54FYq0hqvjz0AfN4ui31V0
3tGHZL8pA/GVd7b75RPFEFJoiX/xABC1kAQu0ASkM+VQzLLJrLF11n/HKWAfAn/C
z4oyaBwVFiXhaM7mxWt6I+hpOfyDM5d9++iyQbz5ysJaZDVVM5SjWFz0T7tF91Ub
XdpS70ybAgMBAAECggEAOmVIkk5uE/HCixh/p3ciE7PucE+pgrxZc9c8F7pwYmdR
pfg9SRIjcYcxLpHt2LrrsMGZ6iE0xIKwJKcyYpR0VuzL4N4mb6x7X+ZjCWZroxxR
X1PLbs06QBWacITXL0ZVGNzOiHN8XCmXzNhuPdML70D9FcWCaaNgvZKIgT+a1YV7
qr0Vm3AWghGIZuIxBJ862cfr0tSAwzKPnp/GTxlcYfBIGpBCJ3y67cR95qGPEJyO
BSjnUZsxe2dIjCV+S7CWrIYdj4HTC/mKvmWqAz8vi/IQj/FgtVPnYFkUh8HQzph0
PskxnUWU6sUIo9/+QluQpef9EXIbOgpX/Dku9Dm04QKBgQDRk+SNNxM+yFzuedae
iEEVKZnwyVXkqbaJzf0p1IVxbhslwbms3IGDR9ZwWAeli3XPt+FjtiGGabIQnhKu
yNfm7HV3KqR0MRBJYHN2wzfLAE8xQG/qDPRKPPp4neU8o6qqihmkurF1soz18JAH
0PlBMAXlmo537f+aLMczhkPPzwKBgQDNk1UaXb3x2p2ILPVjbYTF3PxfeHYfka+t
EAkAYIPDCw6CTgq4CMvIkcREMklSBNz9po9Hr/8EtM1ZGFaPZ702pJ0gUwkxe1YP
Y2QKsCeYJkaoO+a9PQNJRLjOCMWLlnsRtNMV6vbJ9CM8qjc4s+UYCc7OyMPeBdBZ
ugY/QgM9dQKBgQCUIYZf0dfGfnRBEtkBgKkPvjHSoVwWnWYqDPCtykrvm7WQgFcu
uUTJd9M34OC2v9Xrlbq3cZpMmRSE7lWiOM9xpxx3uCo4/hzW4Fd8UAt1bqiK1VLF
CZb5ihQ3gNLwg3YzyBzL9DFOUX+Urg3/mFM1Ii5o1U9xsUUCwjeiUXpIvQKBgDK3
Lj+a8MlBzatSrBcjZaYKpphG951CK7zeP9o/9UGg8Ktk5XARe3S3wVuxrDT3zi0l
ciOVX6yhjid0waYPSba5Vaor0hDLBKg3NO8OFjaK+tN2M65r5uukcJMjxthw/1uW
6Jx3ovqfqDHHLGhouRP9F3AcR3X2qTf5lKD2gCYhAoGBAKsJG87DU1G1RQvnURQY
P2gTSJQMf+lgIToGTxOKgqOcNJIBlqu5OFXKxGDDAttN1JOJ3Q8aCK/ljOcq/pxa
NjjxgGrxxEOVsZ3J6PKYvtaOI2eEMA3QoqGAKPVRf5w1zJPl+Qgaz9NYAm0wDSgE
v1zzbdl0HJ0aZeUMt6iEO5qO
-----END PRIVATE KEY-----
'''
_PRIVATE_KEY_PASSWORD = b'test'
_PUBLIC_KEY = b'''-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQEAqEwLnQLXXSq3maJd7w4FnaFekT94CLY939sS8j/Dzab5h7LxpmHb
kPvXt6AiV+iiPgWdJ4bx4TFccNb3VD1R2+Xp6JtZLnWnm98SDhDl8cUPZYM0q5Mg
nfdh67phCuoehZUuICy5hdp9KwHKe9liJeGbqE8qi2PzONIXjHPGaxfV0rX9Dj09
oTj+eBWKtIar489AHzeLot9VdN7Rh2S/KQPxlXe2++UTxRBSaIl/8QAQtZAELtAE
pDPlUMyyyayxddZ/xylgHwJ/ws+KMmgcFRYl4WjO5sVreiPoaTn8gzOXffvoskG8
+crCWmQ1VTOUo1hc9E+7RfdVG13aUu9MmwIDAQAB
-----END RSA PUBLIC KEY-----
'''
_SYMMETRIC_KEY_0_HEX = 'b6d374b3b52a21c05e4b8e4a69e0090753c5582a5fded30344c550b6d59d029e'
_SYMMETRIC_KEY_1_HEX = 'c593759eb8e2b021cb49d78ef0637bdcaa73f2fd6ccc1c1fc0e9c95c87a96305'
_SYMMETRIC_IV_0_HEX = 'ddab224cdcc4a436c8c31a0b507b6870'
_SYMMETRIC_IV_1_HEX = 'c2bb0634b68bfeb09af27ad6f6c8fc2d'
_CLEAR_VALUE_0 = 'kiss'
_CLEAR_VALUE_1 = 0x01
_CIPHERED_VALUE_0 = '9b6759435887cc6a9cceb0ddfc24e92f'
_CIPHERED_VALUE_1 = '62f5c8c3a653549b00dfdc2d08f92986'


class PPEntry():

    _fdtClassMapping = {
        str: fdt.PropStrings,
        int: fdt.PropWords,
        list: fdt.PropBytes
    }

    def __init__(self, name, id, value, type):
        self.node = fdt.Node(name)
        self.node.append(fdt.PropWords('id', id))
        self.node.append(fdt.PropStrings('type', type))
        propClass = fdt.PropBytes
        if isinstance(value, str):
            propClass = fdt.PropStrings
        elif isinstance(value, int):
            propClass = fdt.PropWords
        self.node.append(propClass('value', value))

    def toSign(self, signatureID=16):
        signNode = fdt.Node('signature')
        self.node.append(signNode)
        signNode.append(fdt.PropWords('index', signatureID))

    def toCipher(self, keyID=0, algo='aes', mode='cbc'):
        cipherNode = fdt.Node('cipher')
        self.node.append(cipherNode)
        self.node.append(fdt.Property('to_cipher'))
        cipherNode.append(fdt.PropWords('key_index', keyID))
        cipherNode.append(fdt.PropStrings('algo', algo))
        cipherNode.append(fdt.PropStrings('mode', mode))


def buildDtb(ppEntries):
    dt = fdt.FDT()
    node = fdt.Node('RIP_DATA')
    for ppEntry in ppEntries:
        node.append(ppEntry.node)
    dt.add_item(node)
    return dt


def propParseWords(property: fdt.PropWords):
    result = bytearray()
    for word in property.data:
        for i in range(0, 4):
            result += bytearray([(word & (0xff000000 >> (8 * i))) >> (8 * (3 - i))])
    return result


def checkSignature(signature, pubkeyValue, value, algo='sha256-pss'):
    hashList = {
        'sha256': hashes.SHA256
    }
    paddingList = {
        'pss': asymmetricPadding.PSS
    }
    hash = hashList[algo.split('-')[0]]
    mgf = asymmetricPadding.MGF1(hash())
    padd = paddingList[algo.split('-')[1]](mgf, salt_length=hash.digest_size)
    try:
        pubkey = serialization.load_pem_public_key(pubkeyValue, default_backend())
        pubkey.verify(signature, value, padd, hash())
    except InvalidSignature:
        return False
    return True


def test_buildDTB():
    dt = buildDtb([PPEntry('ARCH_LINUX', id=0, value=0x01, type='raw')])
    result = genpp.main([dt.to_dts()], [], genpp.Env({}))
    diff = fdt.diff(dt, fdt.parse_dtb(result))
    assert diff[1].empty and diff[2].empty, 'Built DTB is different than expected.'


def test_multipleInputs():
    entries = [PPEntry('ARCH_LINUX', id=0, value=0x01, type='raw'),
               PPEntry('SELINUX', id=1, value=0x01, type='raw')]
    dt0 = buildDtb([entries[0]])
    dt1 = buildDtb([entries[1]])
    completeDt = buildDtb(entries)
    result = genpp.main([dt0.to_dts(), dt1.to_dts()], [], genpp.Env({}))
    diff = fdt.diff(completeDt, fdt.parse_dtb(result))
    assert diff[1].empty and diff[2].empty, 'Built DTB does not match concatenation of DTS.'
    result = genpp.main([dt0.to_dts()], [dt1.to_dtb(_DTB_VERSION)], genpp.Env({}))
    diff = fdt.diff(completeDt, fdt.parse_dtb(result))
    assert diff[1].empty and diff[2].empty, 'Built DTB does not match concatenation of DTS and DTB.'


def test_sign():
    env = {'signing_algo': {16: 'SHA256_PSS'},
           'privkey': {16: _PRIVATE_KEY_NOPASSWORD},
           'signature_node_name': {16: 'Signature'}}
    stringEntry = PPEntry('ARCH_LINUX', id=0, value='kiss', type='string')
    intEntry = PPEntry('SELINUX', id=1, value=0x01, type='raw')
    arrayEntry = PPEntry('CENTOS', id=2, value=bytearray('centos\0', 'ascii'), type='string')
    notSignedEntry = PPEntry('DEBIAN', id=3, value=0x02, type='raw')

    for entry in [stringEntry, intEntry, arrayEntry]:
        entry.toSign()

    result = fdt.parse_dtb(genpp.main([buildDtb([intEntry]).to_dts()], [], genpp.Env(env)))
    assert result.exist_node('/RIP_DATA/Signature'), 'No Signature node found.'
    assert result.exist_property('algo', '/RIP_DATA/Signature'), 'No algo found in Signature node.'
    algo = result.get_property('algo', '/RIP_DATA/Signature').value
    assert algo == 'sha256-pss', 'Found algo for signature is not sha256-pss.'
    signature = propParseWords(result.get_property('value', '/RIP_DATA/Signature'))
    assert checkSignature(base64.b64decode(signature), _PUBLIC_KEY,
                          bytearray([0x00, 0x00, 0x00, 0x01]), algo), (
                          'Signature check failed for int value.')

    # Note: this check part is here to test actual implementation,
    # but the embedded implementation does not use it.
    signID = result.get_property('id', '/RIP_DATA/Signature').value
    assert result.exist_node('/RIP_DATA/SELINUX/signature'), (
        'Signature node ID not found in data node.')
    assert result.get_property('index', '/RIP_DATA/SELINUX/signature').value == signID, (
        'Data node sign_index property does not match signature node ID.')

    result = fdt.parse_dtb(genpp.main([buildDtb([stringEntry, intEntry, arrayEntry]).to_dts()], [], genpp.Env(env)))
    signature = propParseWords(result.get_property('value', '/RIP_DATA/Signature'))
    assert checkSignature(base64.b64decode(signature), _PUBLIC_KEY,
                          bytearray('kiss', 'ascii') + bytearray([0x00, 0x00, 0x00, 0x01]) + bytearray('centos', 'ascii'), algo), (
                          'Signature check failed when using mulptiple entries with various value types.')

    result = fdt.parse_dtb(genpp.main([buildDtb([stringEntry, notSignedEntry]).to_dts()], [], genpp.Env(env)))
    signature = propParseWords(result.get_property('value', '/RIP_DATA/Signature'))
    assert checkSignature(base64.b64decode(signature), _PUBLIC_KEY,
                          bytearray('kiss', 'ascii'), algo), (
                          'Signature check failed with some non-signed nodes.')

    result = fdt.parse_dtb(genpp.main([buildDtb([intEntry, stringEntry]).to_dts()], [], genpp.Env(env)))
    signature = propParseWords(result.get_property('value', '/RIP_DATA/Signature'))
    assert checkSignature(base64.b64decode(signature), _PUBLIC_KEY,
                           bytearray('kiss', 'ascii') + bytearray([0x00, 0x00, 0x00, 0x01]), algo), (
                          'Signature check failed when changing ID order.')

    try:
        env['privkey'][16] = _PRIVATE_KEY
        env['privkey_password'] = {16: b'this is a wrong password'}
        result = fdt.parse_dtb(genpp.main([buildDtb([stringEntry]).to_dts()], [], genpp.Env(env)))
        passed = True
    except ValueError:
        passed = False
    assert not passed, 'Signature loaded with wrong password, should not happen.'

    env['privkey_password'] = {16: _PRIVATE_KEY_PASSWORD}
    result = fdt.parse_dtb(genpp.main([buildDtb([stringEntry]).to_dts()], [], genpp.Env(env)))
    signature = propParseWords(result.get_property('value', '/RIP_DATA/Signature'))
    assert checkSignature(base64.b64decode(signature), _PUBLIC_KEY,
                          bytearray('kiss', 'ascii'), algo), (
                          'Signature check failed for password protected private key.')


def test_cipher():
    """
    TODO: check signature of ciphered data
    TODO: check signed becomes ciphered
    """

    env = {
        'symmetric_key': {
            0: bytearray.fromhex(_SYMMETRIC_KEY_0_HEX),
            1: bytearray.fromhex(_SYMMETRIC_KEY_1_HEX)
        },
        'symmetric_iv': {
            0: bytearray.fromhex(_SYMMETRIC_IV_0_HEX),
            1: bytearray.fromhex(_SYMMETRIC_IV_1_HEX)
        },
        'key_name': {
            0: 'key-name-0',
            1: 'key-name-1'
        },
        'signing_algo': {16: 'SHA256_PSS'},
        'privkey': {16: _PRIVATE_KEY_NOPASSWORD},
        'signature_node_name': {16: 'Signature'}
    }
    entry0 = PPEntry('ARCH_LINUX', id=0, value=_CLEAR_VALUE_0, type='string')
    entry1 = PPEntry('SELINUX', id=1, value=_CLEAR_VALUE_1, type='raw')
    entry0.toCipher(0, 'aes', 'cbc')
    entry1.toCipher(1, 'aes', 'cbc')
    entry0.toSign()

    result = fdt.parse_dtb(genpp.main([buildDtb([entry0, entry1]).to_dts()], [], genpp.Env(env)))
    assert not result.exist_property('/RIP_DATA/ARCH_LINUX/to_cipher'), 'Ciphered node retained "to_cipher" property'
    assert result.exist_node('/RIP_DATA/ARCH_LINUX/cipher'), 'Ciphered node miss "cipher" subnode'
    assert result.exist_property('key_index', '/RIP_DATA/ARCH_LINUX/cipher'), 'Ciphered node has no property "key_index"'
    assert result.exist_property('key_name', '/RIP_DATA/ARCH_LINUX/cipher'), 'Ciphered node has no property "key_name"'
    assert result.exist_property('format', '/RIP_DATA/ARCH_LINUX/cipher'), 'Ciphered node has no property "format"'
    assert (result.get_property('key_index', '/RIP_DATA/ARCH_LINUX/cipher').value == 0
            and result.get_property('key_index', '/RIP_DATA/SELINUX/cipher').value == 1), (
        'Ciphered node key indexes are wrong.')
    assert (result.get_property('key_name', '/RIP_DATA/ARCH_LINUX/cipher').value == 'key-name-0'
            and result.get_property('key_name', '/RIP_DATA/SELINUX/cipher').value == 'key-name-1'), (
        'Ciphered node key names are wrong.')
    assert result.get_property('format', '/RIP_DATA/ARCH_LINUX/cipher').value == 'aes-256-cbc-base64', (
        'Ciphered node encryption format is not right.')

    cipheredValue0 = propParseWords(result.get_property('value', '/RIP_DATA/ARCH_LINUX'))
    cipheredValue1 = propParseWords(result.get_property('value', '/RIP_DATA/SELINUX'))
    assert base64.b64decode(cipheredValue0) == bytearray.fromhex(_CIPHERED_VALUE_0), (
        'Ciphered value for string parameter is wrong.')
    assert base64.b64decode(cipheredValue1) == bytearray.fromhex(_CIPHERED_VALUE_1), (
        'Ciphered value for integer parameter is wrong.')

    signature = propParseWords(result.get_property('value', '/RIP_DATA/Signature'))
    algo = result.get_property('algo', '/RIP_DATA/Signature').data[0]
    assert checkSignature(base64.b64decode(signature), _PUBLIC_KEY,
                          base64.b64encode(bytearray.fromhex(_CIPHERED_VALUE_0)), algo), (
                          'Signature check failed with a ciphered node.')


def test_idcheck():
    entries = [PPEntry('ARCH_LINUX', id=0, value=0x01, type='raw'),
               PPEntry('SELINUX', id=0, value=0x01, type='raw')]
    try:
        fdt.parse_dtb(genpp.main([buildDtb(entries).to_dts()], [], genpp.Env({})))
        passed = True
    except genpp.BadInputException:
        passed = False
    assert not passed, 'ID duplicates checker failed.'


def test_examples():

    _EXAMPLES_PATH = os.path.dirname(__file__) + '/../doc/source/examples'

    def _loadFileValue(filename, mode='rb'):
        with open(os.path.dirname(__file__) + '/../doc/source/' + filename, mode) as file:
            return file.read()

    def _testExample(exampleName, env):
        infileRegex = re.compile(r'^in(_\d+)?\.dts$')
        inputFiles = [filename for filename in os.listdir(_EXAMPLES_PATH + '/' + exampleName)
                      if infileRegex.match(filename)]
        inDTS = [_loadFileValue('examples/' + exampleName + '/' + infile, mode='r') for infile in inputFiles]
        expected = fdt.parse_dts(_loadFileValue('examples/' + exampleName + '/out.dts', mode='r'))

        result = fdt.parse_dtb(genpp.main(inDTS, [], genpp.Env(env)))
        # Remove the value property of the signature node: it will be different for each generation.
        for signNodePath in ['/RIP_DATA/Signature', '/RIP_DATA/Signature_1']:
            if result.exist_node(signNodePath) or result.exist_node(signNodePath):
                result.remove_property('value', signNodePath)
                expected.remove_property('value', signNodePath)
        diff = fdt.diff(result, expected)
        assert diff[1].empty and diff[2].empty, 'Example DTB build failed : ' + exampleName

    env = {
        'privkey': {16: _loadFileValue('keys/private_key_0.pem'),
                    17: _loadFileValue('keys/private_key_1.pem')},
        'privkey_password': {16: b'test',
                             17: b'test'},
        'signature_node_name': {16: 'Signature',
                                17: 'Signature_1'},
        'signing_algo': {16: 'SHA256_PSS',
                         17: 'SHA256_PSS'},
        'symmetric_key': {
            0: _loadFileValue('keys/key_0.bin'),
            1: _loadFileValue('keys/key_1.bin')
        },
        'symmetric_iv': {
            0: _loadFileValue('keys/iv_0.bin'),
            1: _loadFileValue('keys/iv_1.bin')
        },
        'key_name': {
            0: 'key-name-0',
            1: 'key-name-1'
        }
    }

    for exampleName in [filename for filename in os.listdir(_EXAMPLES_PATH)
                        if filename != '.gitignore']:
        _testExample(exampleName, env)


def test_pylint():
    lintResult = epylint.lint('../genpp.py')
    assert lintResult == 0
