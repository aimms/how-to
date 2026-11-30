Reduce a Loop's Dimensionality
==============================

.. meta::
   :description: A loop over a Cartesian product spends nearly all its time on combinations that do not exist; restating it so the sparse structure of the data drives the iteration cut one real case from 14 seconds to 1.7.
   :keywords: loop, execution efficiency, sparse data, Cartesian product, running index, for statement, performance, lane numbering, dimensionality

A loop written as a direct translation of the requirement often iterates over a Cartesian product where only a
small fraction of the combinations exist. The work spent on the rest is invisible in the code and dominant in the
runtime.

.. seealso::

   * :doc:`../125/125-execution-efficiency`
   * :doc:`../926/926-element-parameters-as-indices-of-sparse-data`: the same principle applied to assignments.

The Case
---------

The requirement: give every *lane* - an ordered pair of locations that exists in ``bp_laneExists(i_locFrom,
i_locTo)`` - a sequential number.

The direct translation loops over both dimensions, tests each pair, and increments a counter:

.. code-block:: aimms

    p_counter := 0;

    for (i_locFrom, i_locTo) do
        if bp_laneExists(i_locFrom, i_locTo) then
            p_counter := p_counter + 1;
            p_laneNumber(i_locFrom, i_locTo) := p_counter;
        endif;
    endfor;

Measured on the customer's data: **about 14 seconds**.

Nothing is wrong with it. It is correct, readable, and it visits every one of the ``card(s_locs)`` squared
combinations to find the few that are lanes.

The Restatement
----------------

Numbering the outgoing lanes per originating location makes only ``i_locFrom`` an explicit dimension, and lets the
sparse structure of ``bp_laneExists`` supply the relevant ``i_locTo`` values:

.. code-block:: aimms

    p_counter := 0;

    for i_locFrom do
        p_laneNumber(i_locFrom, i_locTo) := p_counter + ord(i_locTo)
                                              $ bp_laneExists(i_locFrom, i_locTo);
        p_counter := p_counter + count( i_locTo | bp_laneExists(i_locFrom, i_locTo) );
    endfor;

Measured on the same data: **about 1.7 seconds** - roughly eight times faster for the same result.

The gain does not come from doing less arithmetic. It comes from the inner dimension no longer being an explicit
loop: inside an assignment, a running index visits only where the identifier holds data, so the combinations that
are not lanes are never reached.

When This Applies
------------------

Look for it whenever a loop's cost tracks the size of an index product rather than the amount of data. The
signature is a ``for`` over several indices whose body opens with an ``if`` testing whether this combination is one
of the interesting ones.

The fix is not always as neat as above, and it is worth checking that the restatement really is equivalent - the
ordering guarantees of the two versions differ, which matters when the numbering has to be reproducible. But the
direction is reliable: move dimensions out of the explicit loop and let the data's own sparsity decide what gets
visited.
