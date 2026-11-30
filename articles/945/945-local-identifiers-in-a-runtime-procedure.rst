Give a Runtime-Created Procedure Local Identifiers
==================================================

.. meta::
   :description: Model-edit procedures cannot create local identifiers, which blocks building a generic utility that takes a set by name; declaring them in a normal section and then moving that section inside the procedure gets around it.
   :keywords: model edit functions, local identifier, runtime library, declaration section, me::Move, procedure arguments, generic utility, set name as string

A generic utility - one that operates on any set given its *name* as a string - runs into a restriction that is
easy to hit and hard to see a way past.

Procedure arguments in AIMMS are always **local** identifiers, and local identifiers cannot be created by the
model-edit procedures. So the obvious approach, generating a matching local set argument at runtime to receive the
requested set's elements, does not work.

.. seealso::

   * `Runtime libraries and the model edit functions <https://documentation.aimms.com/language-reference/advanced-language-components/model-structure-and-modules/runtime-libraries-and-the-model-edit-functions.html>`__
   * :doc:`../944/944-referencing-an-identifier-by-name`

The Way Around
---------------

Do not create the identifiers as local. Create them as ordinary ones, and then move where they live:

#. Build a **declaration section** with the identifiers the procedure needs as arguments - for reading a set by
   name, an integer set and a string parameter indexed over it.
#. **Move that section to be a section inside the procedure**, again through the model-edit procedures.

They start as normal identifiers, which the model-edit procedures *can* create, and become effectively local to the
procedure once the section is relocated into it.

What the Utility Ends Up Looking Like
--------------------------------------

For the read-a-set-by-name case:

* **input** - the set's name, as a string;
* **output** - an integer set with as many elements as the target set, and a string parameter over it holding the
  target set's element names.

The integer set is the piece that makes this generic. Returning the elements as strings over a plain integer index,
rather than as a set over the original's range, is what lets one procedure serve any set - the caller does not have
to have declared anything matching the set being read.

.. note::
   A complete example project, ``GetSetData.zip``, is attached to the source community thread.

When It Is Worth It
--------------------

This is machinery, and it earns its place for genuinely generic utilities - a diagnostic dump, an export routine
that should work across a whole model without a hard-coded list of sets.

For anything less than that, passing the set itself as an argument is simpler and does not need any of it. The
technique exists because a *name* was the only thing available, which happens when the name comes from data or from
outside the model.
