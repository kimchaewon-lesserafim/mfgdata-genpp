Ciphering
^^^^^^^^^^^^^^^^^
Here you can see how to cipher a PP entry.

:Inputs:

    .. literalinclude:: examples/ciphering/in_shortened.dts
        :language: none
        :emphasize-lines: 8-13


:Output:

    .. literalinclude:: examples/ciphering/out_shortened.dts
        :language: none
        :emphasize-lines: 8-12

:Explanations:

    * Input contains a ``cipher`` node, with ciphering specs and the key index in environment variables.
    * Input is flagged to be ciphered by the script with the ``to_cipher`` property.
    * ``cipher`` node is changed in output, and new properties are added: key index, name and algorithm
      for deciphering.
    * ``to_cipher`` property is removed, once the ciphering has been done.
