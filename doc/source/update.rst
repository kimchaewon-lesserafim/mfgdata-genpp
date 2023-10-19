Update already built DTB
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
This example takes two inputs:

* an already built (by third-party ?) DTB, here described in its DTS form
* a DTS containing entries to be added.

There is no order requirement, all inputs will be merged at the end.

:Inputs:

    .. literalinclude:: examples/update/in_0_shortened.dts
        :language: none
        :emphasize-lines: 16

    .. literalinclude:: examples/update/in_1_shortened.dts
        :language: none


:Output:

    .. literalinclude:: examples/update/out_shortened.dts
        :language: none
        :emphasize-lines: 24

:Explanations:

    * New node is added to the output.
    * As both entries use a common signature ID, ``Signature`` node is updated to sign both entries.