Control What a Case Stores With Content Types
=============================================

.. meta::
   :description: A Case Content Type limits which identifiers a case saves, which keeps case files small and lets data be loaded for a selection of identifiers; defined parameters need not be stored because they recompute on load.
   :keywords: case content type, AllCaseFileContentTypes, CaseContentType, defined parameter, AllDefinedParameters, case size, data manager, CaseFileSave

A case is AIMMS's snapshot of data, and by default it holds everything. A **Case Content Type** narrows that to a
chosen set of identifiers - which keeps case files small, and makes it possible to load data for only part of the
model.

.. seealso::

   * `Case management <https://documentation.aimms.com/user-guide/data-management/case-management/index.html>`__

What Gets Restored, and Why
----------------------------

Take four scalar parameters where ``c`` is *defined* as ``a * b``, with ``a = 3``, ``b = 4``, ``d = 5``.

Saving with a content type of ``{ a, b }`` stores those two only. Reloading gives:

* ``a`` and ``b`` - restored, because they were stored.
* ``c`` - has a value, because it is a defined parameter and recomputes from ``a * b``. It was never in the case.
* ``d`` - has no value. It was excluded.

That distinction is the whole point of the mechanism. A defined parameter is derivable, so storing it is wasted
space; excluding every definition from a content type costs nothing and can shrink a case considerably.

Building One in Code
---------------------

.. code-block:: aimms

    ! Everything in the current content type that is a set or a parameter,
    ! minus anything carrying a definition.
    s_cc := ( Main_CaseContentType - AllDefinedParameters ) * ( AllSets + AllParameters );

    ! The control set itself has no business being inside a case.
    s_cc -= 's_cc';

    ! Exclude a specific identifier.
    s_cc -= 'd';

    ! Register it as an available content type.
    AllCaseFileContentTypes += 's_cc';

Two of those lines are easy to omit and both cause confusion later.

Removing ``AllDefinedParameters`` is what implements the reasoning above. Removing ``'s_cc'`` from itself matters
because the control set is an ordinary set, so it would otherwise be stored in every case it governs - and a case
carrying its own content definition will overwrite that definition when loaded into a model whose content type has
since changed.
