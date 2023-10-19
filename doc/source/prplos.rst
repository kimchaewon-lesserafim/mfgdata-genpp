Prpl OS
^^^^^^^
Here you can see how to convert a simple, ciphered, or signed RIP for PrplOS.
The RIPs for PrplOS should behave the same as for SOP. They can be called with the same commands as explained in the examples above.

:Inputs:

This is the simple version of the prplOS rip: in_prplos_simple.dts.
    .. literalinclude:: examples/prplos/in_prplos_simple.dts
        :language: none

In in_prplos_ciphered.dts, the fields SERIAL_NUMBER and BASE_MAC_ADDRESS are ciphered.
    .. literalinclude:: examples/prplos/in_prplos_ciphered.dts
        :language: none
        :emphasize-lines: 7-12, 17-22

In in_prplos_signed.dts, the field MANUFACTURER contains a signature.
    .. literalinclude:: examples/prplos/in_prplos_signed.dts
        :language: none
        :emphasize-lines: 7-9, 14-16, 21-23

In in_prplos_ciphered_signed.dts, the fields SERIAL_NUMBER and BASE_MAC_ADDRESS are ciphered and the field MANUFACTURER contains a signature.
    .. literalinclude:: examples/prplos/in_prplos_ciphered_signed.dts
        :language: none
        :emphasize-lines: 7-12, 17-22, 27-29


:Output:

out_prplos_simple.dts:
    .. literalinclude:: examples/prplos/out_prplos_simple.dts
        :language: none

out_prplos_ciphered.dts:
    .. literalinclude:: examples/prplos/out_prplos_ciphered.dts
        :language: none
        :emphasize-lines: 11-14, 21-24

out_prplos_signed.dts:
    .. literalinclude:: examples/prplos/out_prplos_signed.dts
        :language: none
        :emphasize-lines: 11-13, 20-22, 29-31, 34-39

out_prplos_ciphered_signed.dts:
    .. literalinclude:: examples/prplos/out_prplos_ciphered_signed.dts
        :language: none
        :emphasize-lines: 11-14, 21-24, 31-33, 36-41

:Explanations:

    * Currently only the simple, ciphering, and signing actions have been tested.
    * The behavior is the same as in the ciphering example for SOP.
        * Input contains a ``cipher`` node, with ciphering specs and the key index in environment variables.
        * Input is flagged to be ciphered by the script with the ``to_cipher`` property.
        * ``cipher`` node is changed in output, and new properties are added: key index, name and algorithm
          for deciphering.
        * ``to_cipher`` property is removed, once the ciphering has been done.
    * The behavior is the same as in the signing example for SOP.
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

:PrplOS Template:

You can find an input and output template for PrplOS. This is done acording to `The prpl Secure Manufacturing
Data Standard`.

:Input Template:

In in_prplos_template.dts:
    .. literalinclude:: examples/prplos/in_prplos_template.dts
        :language: none

:Output Template:

out_prplos_template.dts:
    .. literalinclude:: examples/prplos/out_prplos_template.dts
        :language: none
