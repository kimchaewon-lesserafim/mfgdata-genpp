Multiple signing
^^^^^^^^^^^^^^^^^^^^^^^^
This example shows how to sign different nodes with different keys.
Please read Signing example first.

.. warning:: Do not use this feature for now, multiple signatures is not yet supported: see main page.

:Inputs:

    .. literalinclude:: examples/multisigning/in_shortened.dts
        :language: none
        :emphasize-lines: 8-10,16-18


:Output:

    .. literalinclude:: examples/multisigning/out_shortened.dts
        :language: none
        :emphasize-lines: 21,27

:Explanations:

    * Two signature nodes are added to output, instead of a single one when using only one signature.
      Their name match the names specified by the environment, and the entries they sign could be found
      by looking up the ``signature/index`` property of the entries, pointing to a signature node.
