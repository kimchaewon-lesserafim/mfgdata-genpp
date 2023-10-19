Multiple ciphering
^^^^^^^^^^^^^^^^^^^^^^^^^^
This example shows how to cipher different nodes with different keys.
Please read Ciphering example first.

:Inputs:

    .. literalinclude:: examples/multiciphering/in_shortened.dts
        :language: none
        :emphasize-lines: 10,21


:Output:

    .. literalinclude:: examples/multiciphering/out_shortened.dts
        :language: none
        :emphasize-lines: 9-10,19-20

:Explanations:

    * Output contains two nodes, each with a ``key_index`` referencing the key used to cipher it.
      The deciphering utility will ten be able to select the right key to decipher it.
    * Algorythm can be different as well, as long as it is supported.