Restrict a Variable to a Dynamically Chosen Subset
==================================================

.. meta::
   :description: A binary parameter used as a variable's index-domain condition makes the domain data-driven rather than hardcoded, which the end user can edit as checkboxes - and is what replaces deprecated Compound Sets for valid-combination domains.
   :keywords: index domain, binary parameter, domain condition, dynamic domain, compound set, deprecated, checkbox, valid combinations, ord

A variable that should exist only for some combinations of its indices is usually written with a fixed condition -
``ord(i) = 1 or ord(i) = 3 or ord(i) = 6``. That works and cannot be changed without editing the model.

.. seealso::

   * :doc:`../614/614-simple-set-compound-set-relation`
   * :doc:`../109/109-deprecate-compound-sets-overview`

A Parameter as the Condition
-----------------------------

Declare a binary parameter over the same set and use it as the domain condition:

.. code-block:: aimms

    Parameter bp_selected {
        IndexDomain : i;
        Range       : binary;
    }

    Variable v_capacity {
        IndexDomain : (i,g,ng) | bp_selected(i);
    }

Because the condition is data, the domain follows it. A procedure can set it, and so can the end user - AIMMS
renders a binary parameter used this way as checkboxes - and the variable's domain updates with no model change.

The important consequence is on the generated matrix: excluded combinations are not generated at all, so this is
not a constraint fixing variables to zero but a genuinely smaller model. See
`the domain condition <https://documentation.aimms.com/language-reference/non-procedural-language-components/parameter-declaration/parameter-declaration-and-attributes.html>`__.

Replacing a Compound Set
-------------------------

The same technique covers what Compound Sets did, and they are deprecated.

Where a variable should exist only over *valid combinations* of elements from two different sets - only the
``(bus, genTech)`` pairs representing a possible new generator - declare a binary parameter over both indices:

.. code-block:: aimms

    Parameter bp_validPair {
        IndexDomain : (i_bus, i_genTech);
        Range       : binary;
    }

    Variable v_newCapacity {
        IndexDomain : (i_bus, i_genTech) | bp_validPair(i_bus, i_genTech);
    }

The pairs come from data - read from a table, or derived - rather than from a set whose elements are the pairs
themselves.

Why This Is Better Than the Compound Set
-----------------------------------------

Beyond not being deprecated: the validity is visible as ordinary data that can be inspected, exported, and edited
in the interface, and the indices stay the model's own indices. A compound set introduced a third set whose
elements existed only to encode pairs, which then had to be kept in step with both parents.
