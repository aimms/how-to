Generate Combinations of a Set
==============================

.. meta::
   :description: Building a set whose elements are the combinations of another set - subsets up to a given size, or every on/off pattern - with SetElementAdd and ord comparisons, plus the scaling limit that decides whether either is usable.
   :keywords: SetElementAdd, FormatString, combinations, cardinality, ord, LoopCount, ElementRange, binary combinations, power, combinatorial explosion

Two related requirements come up regularly: a set whose elements are the *subsets* of a base set up to some size,
and a matrix of every on/off pattern over a fixed list of components. Both are loops over generated element names,
and both have the same limit.

.. seealso::

   * :doc:`../926/926-element-parameters-as-indices-of-sparse-data`

Subsets up to a Given Size
---------------------------

From ``s_customers`` with 30 elements, produce a set holding every combination of one, two or three of them, usable
as the elements of a routes set.

The generation is one loop per cardinality. The ``ord`` comparisons are what keep each combination appearing once
rather than once per permutation:

.. code-block:: aimms

    empty s_combinations;

    for i_c1 do
        SetElementAdd( s_combinations, ep_new, i_c1 );
    endfor;

    for (i_c1, i_c2) | ord(i_c1) < ord(i_c2) do
        sp_new := FormatString( "%e - %e", i_c1, i_c2 );
        SetElementAdd( s_combinations, ep_new, sp_new );
    endfor;

    for (i_c1, i_c2, i_c3) | ord(i_c1) < ord(i_c2) and ord(i_c2) < ord(i_c3) do
        sp_new := FormatString( "%e - %e - %e", i_c1, i_c2, i_c3 );
        SetElementAdd( s_combinations, ep_new, sp_new );
    endfor;

Without the strictly-increasing conditions the second loop would add both ``1 - 2`` and ``2 - 1``, which are the
same combination under a different name - and being different *names*, the set would contain both.

Every On/Off Pattern
---------------------

For ``n`` components, all 2\ :sup:`n` availability patterns as rows of a 0/1 matrix. The trick is that a row index
counted from 0 upwards, written in binary, *is* the pattern:

.. code-block:: aimms

    s_components := data { K1, K2, K3 };

    p_nComponents   := card( s_components );
    p_nCombinations := power( 2, p_nComponents );

    s_combinations  := ElementRange( 1, p_nCombinations, 1, "C" );

Then a helper function returning the fixed-length binary representation of a decimal number, and one loop over the
combinations using the built-in ``LoopCount``, taking the binary of ``LoopCount - 1`` so the first row is all
zeros and reading each component's value out of that string.

.. tip::
   If the actual goal is to let someone *enter* combinations rather than enumerate them all, none of this is
   needed. A binary parameter over ``(s_combinations, s_components)`` with ``Range: binary`` renders as a grid of
   checkboxes in both WebUI and the Developer interface.

The Limit on Both
------------------

The result size is combinatorial, so both techniques are for small ``n`` only. At 20 components there are already
more than a million patterns; at 30, more than a billion. Neither is usable as a candidate set in an optimization
model at that size.

When ``n`` is not small, the question to answer first is which combinations are actually worth having - filtering by
a probability threshold, a cost bound, or feasibility - and generating only those. Enumerating the full space and
filtering afterwards fails at exactly the sizes where the filtering would have mattered.
