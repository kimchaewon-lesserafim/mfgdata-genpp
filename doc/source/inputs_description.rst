API
===

This section documents the two input types of the script: the DTS/DTB files, and the environment
variables.

DTS/DTB files are used as the core information providers, while environment variables are used as
settings.


Environment variables
---------------------

Signature related
^^^^^^^^^^^^^^^^^
All variables related to a signature are linked by a postfixed ID, and only nodes referencing an ID
will be signed by the matching private key. Mind that, this ID is used for the ``id`` property of the
resulting signature node. For instance, these parameters will be used for generation of the signature
node with ``id = <0x06>``:

.. code-block:: shell

    GENPP_PRIVKEY_6=somefile.pem
    GENPP_SIGNING_ALGO_6=SHA256_PSS

.. warning::
    Only use a single signature, see main page.

GENPP_PUBKEY_{index}
"""""""""""""""""""""
:Type: ``file path``, ``pem``
:Required: ``yes if index required by DTS``
:Default value: ``none``

Public key file path. Only support PEM format.


GENPP_PRIVKEY_{index}
"""""""""""""""""""""
:Type: ``file path``, ``pem``
:Required: ``yes if index required by DTS``
:Default value: ``none``

Private key file path. Only support PEM format.


GENPP_PRIVKEY_PASSWORD_{index}
""""""""""""""""""""""""""""""
:Type: ``direct value``, ``string``
:Required: ``yes if matching private key is protected``
:Default value: ``none``

Matching private key password. Do not provide the environment variable if the private key is not
protected.


GENPP_SIGNATURE_NODE_NAME_{index}
"""""""""""""""""""""""""""""""""
:Type: ``direct value``, ``string``
:Required: ``yes if index required by DTS``
:Default value: ``none``

The generated signature node will take the name provided by this variable. If a node already exists
with this name, the node will be overwritten: this behavior enables dtb updates.

.. warning:: Only use the value ``Signature`` for now, see main page.


GENPP_SIGNING_ALGO_{index}
"""""""""""""""""""""""""""""""""
:Type: ``direct value``, ``string``
:Required: ``no``
:Default value: ``SHA256_PSS``

Algorithm used fot signature generation. Supported algorithms:

* ``SHA256_PSS``



Ciphering related
^^^^^^^^^^^^^^^^^
All variables related to a cipher are linked by a postfixed ID, and node referencing this ID will use
the matching variables. Ciphering details are described in the DTS itself, the variables are only here
for settings such as keys and IVs.


GENPP_SYMMETRIC_KEY_{index}
"""""""""""""""""""""""""""""""""
:Type: ``file path``, ``binary``
:Required: ``yes if index required by DTS``
:Default value: ``none``

Private key file path. Only support binary format.

GENPP_SYMMETRIC_IV_{index}
"""""""""""""""""""""""""""""""""
:Type: ``file path``, ``binary``
:Required: ``yes if index required by DTS``
:Default value: ``none``

IV file path. Only support binary format.

GENPP_KEY_NAME_{index}
"""""""""""""""""""""""""""""""""
:Type: ``direct value``, ``string``
:Required: ``yes if index required by DTS``
:Default value: ``none``

Key name hint, used by deciphering utility to use the right key.



Others
^^^^^^

GENPP_DTB_VERSION
"""""""""""""""""

:Type: ``direct value``, ``integer``
:Required: ``No``
:Default value: ``17``

Used to populate the version field of the DTB header.




DTS files
---------
DTS files are the main input of this tool: they contain the actual data and its desciption.
Some properties should be provided by the input DTS, and some others are populated by the tool.

Global format SOP build
^^^^^^^^^^^^^^^^^^^^^^^

::

    /dts-v1/;

    / {
        RIP_DATA {
            ENTRY_0_NAME {
                ...
                properties
                ...
            };
            ENTRY_1_NAME {
                ...
                properties
                ...
            };
        };
    };

Global format PrplOS build
^^^^^^^^^^^^^^^^^^^^^^^^^^

::

    /dts-v1/;

    / {
        MFG_DATA {
            ENTRY_0_NAME {
                ...
                properties
                ...
            };
            ENTRY_1_NAME {
                ...
                properties
                ...
            };
        };
    };

Node properties
^^^^^^^^^^^^^^^

id
""
:Type: ``integer``
:Provider: ``user``
:Required: ``yes``


The PP entry ID. Should be unique.

.. note:: This is only used for SOP builds! For PrplOS, there is no id property.

type
""""
:Type: ``string``
:Provider: ``user``
:Required: ``yes``

Data type. Supported types are:

* ``string``
* ``raw``

value
"""""
:Type: ``undefined``
:Provider: ``user``
:Required: ``yes``

The entry actual value. It will be modified by the script if ciphering is required.

signature
""""""""""
:Type: ``node``
:Provider: ``user``
:Required: ``yes if entry to be signed``

Add this node if you want the entry to be signed.
This node contains information linking it to its signature:
* ``index`` The ID property of the signature entry verifying this node.

The resulting node could be::

    SOME_ENTRY {
        ...
        id = <3>;
        signature {
            index = <10>;
        };
    };

index
#####
:Type: ``integer``
:Provider: ``user``
:Required: ``yes if entry to be signed``

The node ID for signature signing this node.

.. note:: For now, this property does not allow an entry to be verified by multiple signatures.

to_cipher
"""""""""
:Type: ``property``
:Provider: ``user``
:Required: ``yes if entry to be ciphered``

This property should be added to entries to be ciphered. No need for a value (i.e. ``to_cipher;``).

cipher
""""""
:Type: ``node``
:Provider: ``user``
:Required: ``yes if entry to be ciphered``

Add this node if you want the entry to be ciphered. The node will be removed after ciphering step.
The node will describe the ciphering with its (mandatory) properties:

* ``key_index`` the related key index for environment variables
* ``algo`` The ciphering algorithm. Supported algorithms: ``aes``
* ``mode`` The ciphering mode. Supported modes: ``cbc``

The resulting node could be::

    SOME_ENTRY {
        ...
        id = <3>;
        cipher {
            key_index = <0>;
            algo = "aes";
            mode = "cbc";
        };
    };

key_index
#########
:Type: ``integer``
:Provider: ``tool``

Set to the key index specified in the former cipher node, after ciphering.

enc_format
##########
:Type: ``string``
:Provider: ``tool``

Set to describe the encription format based on the cipher node, after ciphering.







