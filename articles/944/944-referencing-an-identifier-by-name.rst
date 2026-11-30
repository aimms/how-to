Reference an Identifier by Its Name
===================================

.. meta::
   :description: There is no equivalent of Python's globals lookup - a string cannot become an identifier reference on the right-hand side of an assignment; the way round it is to generate a procedure containing one explicit assignment per identifier and compile it at runtime.
   :keywords: model edit functions, me::CreateLibrary, me::SetAttribute, me::Compile, apply, runtime library, FormatString, AllParameters, dynamic procedure, string to identifier

AIMMS has no counterpart to Python's ``globals()["x"]``. A string or element name cannot be turned into an
identifier reference and used on the right-hand side of an assignment.

The situation where this bites: a subset of :any:`AllParameters` holds a family of identifiers that differ only by
name, and each one's data has to be copied into a differently-indexed target - with the target's first index saying
which source it came from.

The answer is to generate the code that names them, and compile it.

.. seealso::

   * `Runtime libraries and the model edit functions <https://documentation.aimms.com/language-reference/advanced-language-components/model-structure-and-modules/runtime-libraries-and-the-model-edit-functions.html>`__

The Setup
----------

.. code-block:: aimms

    Section Section_1 {
        Parameter p_param {
            IndexDomain : (i_set1, i_set2);
        }
    }

    Set s_sources {
        SubsetOf   : AllParameters;
        Index      : i_source;
        Definition : AllParameters * Section_1;    ! every parameter declared in Section_1
    }

    Parameter p_collected {
        IndexDomain : (i_source, i_set1, i_set2);
    }

Generating the Procedure
-------------------------

One generated line per source identifier, then compile and run:

.. code-block:: aimms

    ! Start from a clean slate - a previously generated library is still there.
    ep_library := StringToElement( AllIdentifiers, "CopyValues", 0 );
    if ep_library then
        me::Delete( ep_library );
    endif;

    ep_library   := me::CreateLibrary( "CopyValues", "cv" );
    ep_procedure := me::Create( "pr_copyValues", newType : 'procedure', parentId : ep_library );

    sp_body := "";
    for i_source do
        sp_body := sp_body + FormatString(
            "p_collected('%e', i_set1, i_set2) := %e(i_set1, i_set2);\n", i_source, i_source );
    endfor;

    me::SetAttribute( runtimeId : ep_procedure, attr : 'Body', txt : sp_body );
    me::Compile( ep_library );

    apply( ep_procedure );

The two ``%e`` conversions in the same ``FormatString`` do different jobs: the first writes the element's name as a
*quoted index value*, the second writes it as the *bare identifier* being read. That second one is the whole point -
it is where the string becomes code.

Supporting Declarations
------------------------

.. code-block:: aimms

    ElementParameter ep_library   { Range: AllIdentifiers; }
    ElementParameter ep_procedure { Range: AllSymbols; Default: 'pr_noop'; }
    StringParameter  sp_body;

    Procedure pr_noop;     ! so ep_procedure has a valid default before generation

The no-op procedure exists because ``ep_procedure`` needs a default that ``apply`` would accept. Without it the
model does not compile before the generation has ever run.

Before Reaching for This
-------------------------

Deleting and recreating the library each time is not optional - a stale generated procedure will happily run
against identifiers that have since changed.

It is also worth checking whether the family of identifiers needs to exist. A single parameter with one extra index
solves the same problem without any of this. Code generation is the answer when the identifiers are
genuinely separate - because they come from different libraries, or carry different units, or are written to by
different parts of the model - not when they are separate by accident.
