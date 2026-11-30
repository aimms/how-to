Grow an Index Set Inside a Loop
===============================

.. meta::
   :description: Recording one result per iteration when the iteration count depends on runtime values needs the indexing set built as the loop runs, with SetElementAdd returning each new element into an element parameter.
   :keywords: SetElementAdd, element parameter, while loop, loopcount, FormatString, ElementRange, parameter sweep, epsilon constraint, dynamic set

A parameter sweep between two bounds with a given increment has an iteration count that depends on all three, so
there is no set to index the per-iteration results by. Build it as you go.

The Declarations
-----------------

.. code-block:: aimms

    Set s_cycles {
        Index     : i_cycle;
        Parameter : ep_cycle;
    }

    Parameter p_totalCost {
        IndexDomain : i_cycle;
    }

The ``Parameter`` attribute on the set is what declares ``ep_cycle``, the element parameter that
:any:`SetElementAdd` writes each new element into.

The Loop
---------

.. code-block:: aimms

    empty s_cycles;
    p_epsilon := p_boundaryLow;

    while p_epsilon <= p_boundaryHigh do

        SetElementAdd(
            Setname : s_cycles,
            Elempar : ep_cycle,
            Newname : FormatString( "Cycle-%n", LoopCount ) );

        p_co2Limit := p_epsilon;
        solve mp_minTotalCost;

        p_totalCost(ep_cycle) := mp_minTotalCost.Objective;

        p_epsilon += p_increment;
    endwhile;

Each pass creates a new element and hands it back in ``ep_cycle``, which then indexes that iteration's result. No
pre-sizing, and nothing to keep in step with the bounds.

Using ``LoopCount`` for the element name rather than a counter of your own is one less thing to increment and one
less place to get it wrong.

When Not to Use It
-------------------

If the number of steps is known before the loop starts, this is more machinery than the job needs. Declare the set
over a numeric range with :any:`ElementRange` and use an ordinary ``for``:

.. code-block:: aimms

    Set s_points {
        SubsetOf   : Integers;
        Index      : i_point;
        Definition : ElementRange( 1, p_numberOfPoints );
    }

``SetElementAdd`` earns its place specifically when the count is not knowable in advance: a ``while`` over a
tolerance, a convergence loop, or a sweep whose increment is itself data.

.. seealso::

   * :doc:`../940/940-batch-running-cases-and-scenarios`
   * :doc:`../150/150-solve-in-loop`