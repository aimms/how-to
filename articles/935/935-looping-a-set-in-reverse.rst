Loop Through a Set in Reverse Order
===================================

.. meta::
   :description: There is no reverse keyword for a for loop; the way to iterate backwards is a second subset over the same base set whose OrderBy is the negated rank of the first, including when the original subset is indexed.
   :keywords: for loop, reverse order, OrderBy, ord, user ordering, indexed set, subset, two-argument ord, SubsetOf

A ``for`` loop follows the order of the set it iterates, and there is no keyword to reverse it. What there is
instead is a second subset whose ordering is the first one's, negated.

.. seealso::

   * `The OrderBy attribute <https://documentation.aimms.com/language-reference/non-procedural-language-components/set-declaration/set-declaration-and-attributes.html#the-orderby-attribute>`__

A User-Ordered Subset
----------------------

Declare two subsets of the same base set. The first carries the original order; the second orders by the negated
rank of an element within the first:

.. code-block:: aimms

    Set s_let {
        IndexDomain : i_rowno;
        SubsetOf    : s_alphabet;
        OrderBy     : user;
        InitialData : data { };
    }

    Set s_tel {
        IndexDomain : i_rowno;
        SubsetOf    : s_alphabet;
        OrderBy     : -ord( i_let, s_let(i_rowno) );
        Definition  : s_let(i_rowno);
    }

Looping over ``s_tel`` then walks the same elements backwards.

Two details make this work. ``s_tel`` takes its *contents* from its ``Definition`` - it holds exactly what
``s_let`` holds - while ``s_let``'s contents are assigned in a procedure. And the ordering uses the
**two-argument** form of :any:`Ord`, whose second argument may itself be an indexed set: that is what makes the
rank a position within ``s_let`` rather than within the whole alphabet.

When the Original Subset Is Itself Indexed
-------------------------------------------

An indexed set cannot be declared ``SubsetOf`` another indexed set. So for a subset that already carries its own
index domain - production routes per article, say - the pattern is not to nest them.

Declare **both** indexed sets as subsets of the same underlying set, sharing the index domain, and use the first
one's ordering inside the second exactly as above. The structure is identical; what changes is that neither set
refers to the other through ``SubsetOf``, only through the ``OrderBy`` expression and the ``Definition``.

A Word on Cost
---------------

An ordering other than a root set's natural order makes the identifier references inside the loop random rather than
sequential, which the sparse execution engine pays for. On a small set this is irrelevant; on a large one, it is
worth asking whether the loop genuinely has to run backwards or whether the computation can be restated so it does
not care about direction.
