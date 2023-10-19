Functional examples
===================


Examples describe the functional behavior of the tool, and *should* be used as implementation reference.

Every example output is generated based on a single set of key files (see the Key files section).
Here is the command to run an example:

.. code-block:: shell

    GENPP_SYMMETRIC_KEY_0=key_0.bin \
    GENPP_SYMMETRIC_IV_0=iv_0.bin \
    GENPP_SYMMETRIC_KEY_1=key_1.bin \
    GENPP_SYMMETRIC_IV_1=iv_1.bin \
    GENPP_KEY_NAME_0=key-name-0 \
    GENPP_KEY_NAME_1=key-name-1 \
    GENPP_SIGNING_ALGO_16=SHA256_PSS \
    GENPP_PRIVKEY_16=private_key_0.pem \
    GENPP_PRIVKEY_PASSWORD_16=test \
    GENPP_SIGNATURE_NODE_NAME_16=Signature \
    GENPP_SIGNING_ALGO_17=SHA256_PSS \
    GENPP_PRIVKEY_17=private_key_1.pem \
    GENPP_PRIVKEY_PASSWORD_17=test \
    GENPP_SIGNATURE_NODE_NAME_17=Signature_1 \
    python3 genpp.py output.dtb input0.dts input1.dts ...


Key files
---------

* ``key_0.bin``: Binary file. Hexadecimal equivalent:
    .. literalinclude:: keys/key_0.hex
        :language: none
* ``iv_0.bin``: Binary file. Hexadecimal equivalent:
    .. literalinclude:: keys/iv_0.hex
        :language: none
* ``key_1.bin``: Binary file. Hexadecimal equivalent:
    .. literalinclude:: keys/key_1.hex
        :language: none
* ``iv_1.bin``: Binary file. Hexadecimal equivalent:
    .. literalinclude:: keys/iv_1.hex
        :language: none
* ``private_key_0.pem``: Text file:
    .. literalinclude:: keys/private_key_0.pem
        :language: none
* ``public_key_0.pem``: Text file:
    .. literalinclude:: keys/public_key_0.pem
        :language: none
* ``private_key_1.pem``: Text file:
    .. literalinclude:: keys/private_key_1.pem
        :language: none
* ``public_key_1.pem``: Text file:
    .. literalinclude:: keys/public_key_1.pem
        :language: none


Examples
--------

.. include:: simple.rst
.. include:: ciphering.rst
.. include:: signing.rst
.. include:: securing.rst
.. include:: update.rst
.. include:: multiciphering.rst
.. include:: multisigning.rst
.. include:: complete.rst
.. include:: prplos.rst





