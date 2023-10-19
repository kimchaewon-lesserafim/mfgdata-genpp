Securing
^^^^^^^^^^^^^^^^^
'Securing' in this context means both signing and ciphering.
This example shows a PP entry 'secured'.

:Inputs:

    .. literalinclude:: examples/securing/in_shortened.dts
        :language: none
        :emphasize-lines: 8,11
        


:Output:

    .. literalinclude:: examples/securing/out_shortened.dts
        :language: none
        :emphasize-lines: 8,13

:Explanations:

    * Output contains both expected results according to ciphering and signing example.

.. note::
    Ciphering is done `before` signing, so that signature could be checked without deciphering. This
    enables DTB updates with signature update as well, see update example.

