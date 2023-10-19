Signing
^^^^^^^^^^^^^^^^^
Here you can see how to sign a PP entry.

:Inputs:

    .. literalinclude:: examples/signing/in_shortened.dts
        :language: none
        :emphasize-lines: 8-10


:Output:

    .. literalinclude:: examples/signing/out_shortened.dts
        :language: none
        :emphasize-lines: 8-10,12-17

:Explanations:

    * Input entry has a ``signature`` node: the tool knows this entry is to be signed.
      Input entry has a signing property: ``signature/index``, used to find the signing parameters in
      in the environment (here ``16``, thus ``GENPP_PRIVKEY_16``, among others).
    * Input entry signing properties are retained in the output, ready to be used by the rip reading
      utility.
    * Output contains a new node: ``Signature``. This node name is created from the environment variable
      ``GENPP_SIGNATURE_NODE_NAME_16``.
    * The new signature node ``id`` property matches the ``signature/index``.
    * The new signature node describes all parameters needed to check the signature. Note that, the new
      signature node is not ciphered nor signed: that would not make sense to secure the signature.
