Re-Index Sparse Data Without Visiting the Zeros
===============================================

.. meta::
   :description: Re-indexing sparse data via an element parameter on the right-hand side visits every target combination; putting the inverse mapping on the left-hand side visits only the non-zeros, which on real data is orders of magnitude faster.
   :keywords: sparse data, element parameter, index mapping, assignment, running index, performance, inverse mapping, binary parameter, execution efficiency

Converting a sparse parameter from one set of indices to a related set is a common step, and the natural way to
write it is also the slow way. The difference is which side of the assignment the element parameter sits on, and
on sparse data it decides how much work AIMMS does by orders of magnitude.

.. seealso::

   * :doc:`../125/125-execution-efficiency`

The Two Forms
--------------

Take ``p_source(i)`` over a set with five elements of which two are non-zero, a target ``p_target(j)``, and an
element parameter ``ep_j2i(j)`` giving the ``i`` that each ``j`` maps to.

Written with the element parameter on the **right**:

.. code-block:: aimms

    p_target(j) := p_source( ep_j2i(j) );

the running index is ``j``. AIMMS visits every element of the target set and looks up ``p_source`` for each one -
including every one that returns zero.

Written with the **inverse** mapping on the **left**:

.. code-block:: aimms

    p_target( ep_i2j(i) ) := p_source(i);

the running index is ``i``, and a running index only visits where the identifier holds data. The zeros in
``p_source`` are never touched.

Both produce the same result. The first costs one operation per element of the target set; the second costs one
per non-zero in the source.

What That Means at Scale
-------------------------

The gap only matters when the data is genuinely sparse, and then it matters a great deal. On a real case with
200,000 elements on one side, 2,000 on the other, and 400,000 non-zero source combinations out of a theoretical
4 x 10\ :sup:`8`:

* the right-hand-side form has to check all 4 x 10\ :sup:`8` combinations;
* the left-hand-side form touches the 4 x 10\ :sup:`5` that exist.

Measured, that is the difference between sub-second and unusable.

When You Only Have the Forward Mapping
---------------------------------------

The technique needs the *inverse* element parameter, and models often carry only the forward one - ``ep_b2a(i_b)``
into ``s_a``, with no ``ep_a2b``.

A binary parameter over both indices encodes the same relation and can be used as a domain condition, which keeps
the running index on the sparse side:

.. code-block:: aimms

    p_map(i_a, i_b) := 1 onlyif ( ep_b2a(i_b) = i_a );

    p_target(i_b) := sum( i_a | p_map(i_a,i_b), p_source(i_a) );

Building ``p_map`` costs one pass, which pays for itself immediately if the re-indexing happens more than once -
and it is worth building the genuine inverse element parameter instead if the mapping is one-to-one.
