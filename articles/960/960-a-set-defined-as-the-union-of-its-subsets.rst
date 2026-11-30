A Set Defined as the Union of Its Own Subsets
=============================================

.. meta::
   :description: Defining a parent set as the union of its own subsets is supported and idiomatic, and it works because AIMMS bends two of its own rules to allow it - which is worth knowing when the transient state shows up in a debugger.
   :keywords: set definition, SubsetOf, union, superset violation, dependency order, evaluation order, typed subsets, Locations, Factories

Building a parent set from several typed child subsets is a natural way to model a domain:

.. code-block:: aimms

    Set s_locations {
        Definition : s_factories + s_warehouses + s_stores;
    }

    Set s_factories  { SubsetOf : s_locations; }
    Set s_warehouses { SubsetOf : s_locations; }
    Set s_stores     { SubsetOf : s_locations; }

It works, and it is worth using. But it requires AIMMS to make two exceptions to rules it otherwise enforces
strictly, and knowing about them explains behavior that otherwise looks like a bug.

.. seealso::

   * `Set declaration and attributes <https://documentation.aimms.com/language-reference/non-procedural-language-components/set-declaration/set-declaration-and-attributes.html>`__

Exception One: A Subset May Temporarily Exceed Its Superset
-----------------------------------------------------------

Normally a subset can never hold an element absent from its declared superset.

Enforced strictly here, nothing could ever be added to ``s_factories`` at all - ``s_locations`` only learns of a new
element when its own union definition is re-evaluated, which happens after the addition.

So AIMMS allows the subset to hold elements not yet in the superset, and the relationship is restored once the
parent's definition has been re-evaluated. In between, the model is in a state the ordinary rules forbid, which is
what you may see if you inspect the sets mid-execution.

Exception Two: The Dependency Order Is Broken
----------------------------------------------

AIMMS normally guarantees that everything a definition depends on is up to date before the definition is evaluated.

Here the dependency is circular by construction: the parent depends on the subsets, and the subsets depend on the
parent for their validity. The normal ordering cannot be satisfied, so it is not applied.

Why This Matters in Practice
-----------------------------

Neither exception is a reason to avoid the pattern. It is idiomatic and the alternative - maintaining the parent set
by hand alongside the subsets - is worse in every way that matters.

What they explain is the transient inconsistency. An assertion, a debugger inspection, or a procedure running between
the addition and the re-evaluation can observe a subset that is not a subset. Code that walks the parent set
immediately after adding to a child should not assume the parent has caught up.
