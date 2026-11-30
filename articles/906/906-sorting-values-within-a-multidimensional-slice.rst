Sort the Values Inside a Multidimensional Slice
===============================================

.. meta::
   :description: The Sort operator orders the elements of a one-dimensional set, not the values in a multidimensional parameter; this article shows the flatten-sort-map-back pattern for ranking the values inside each slice.
   :keywords: Sort operator, OrderBy User, multidimensional parameter, slice, ranking, ordered set, ElementRange, flatten, set ordering

AIMMS orders *set elements*, not *values*. Both mechanisms for doing so - the ``OrderBy`` attribute of a set
and the ``Sort`` operator - work on a simple, one-dimensional set. Neither reorders the values held in a
multidimensional parameter.

That leaves a gap when what you want is a ranking of the values inside a slice. Given
``p_foo(i_size, i_car, i_color, i_location)``, you may want ``p_bar(i_size, i_car, i_rank)``, where for each
``(i_size, i_car)`` pair the ranks 1, 2, 3, ... hold that pair's values from ``p_foo`` in ascending order -
irrespective of which ``(i_color, i_location)`` combination produced each one. No single operator does this.
The pattern below does.

.. seealso::

   * `The OrderBy attribute <https://documentation.aimms.com/language-reference/non-procedural-language-components/set-declaration/set-declaration-and-attributes.html#the-orderby-attribute>`__
   * `Set expressions and the Sort operator <https://documentation.aimms.com/language-reference/non-procedural-language-components/set-set-element-and-string-expressions/set-expressions.html>`__

Why a Flattening Step Is Unavoidable
-------------------------------------

``Sort`` needs a one-to-one relationship between the things being ordered and the value that determines
the order. In a multidimensional parameter, the dimensions that are *not* grouping keys - ``i_color`` and
``i_location`` in the example - together identify each value, and ``Sort`` has no way to treat that
combination as a single orderable thing.

So those dimensions have to be collapsed into one flat index first. There is no way around this with the
built-in operators; it has to be done explicitly, one slice at a time.

The Pattern
------------

For each slice - that is, each fixed combination of the dimensions that stay grouped:

#. **Count** the elements in the slice: how many ``(i_color, i_location)`` combinations exist for this
   ``(i_size, i_car)`` pair.

#. **Build a helper set** with one element per element of the slice, sized to that count. :any:`ElementRange`
   is convenient here.

#. **Copy the slice's values into a genuinely one-dimensional parameter** indexed by that helper set,
   assigning each ``(i_color, i_location)`` combination's value to one element of the flat structure.

#. **Sort the flat parameter.** The set receiving the result must be declared with ``OrderBy: User``;
   without it AIMMS stores the resulting elements but discards the ordering, and the whole exercise is lost.

   .. code-block:: aimms

       Set s_orderedPositions {
           SubsetOf : s_positions;
           Index    : i_op;
           OrderBy  : User;
       }

       s_orderedPositions := Sort( i_p in s_positions, p_flatValue(i_p) );

#. **Map the sorted result back** into the output parameter, using the position of each element in
   ``s_orderedPositions`` to decide which rank it occupies.

Then loop over the grouping dimensions and repeat for every slice.

.. note::

   A complete working example project, ``SortMultiDimArr.zip`` - including a UI panel for picking which
   ``(size, car)`` slice to inspect - is attached to the
   `source community thread <https://community.aimms.com/research-aimms-questions-39/sorting-a-multiple-dimensional-array-by-values-with-in-it-1024>`__.

.. spelling:word-list::

   multidimensional
   orderable
