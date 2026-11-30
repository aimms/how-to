Why a Larger MIP Gap Tolerance Changes Nothing
==============================================

.. meta::
   :description: The optimality tolerance is an upper bound on the gap the solver may stop at, not a target; if only one incumbent is ever found and it is already near the bound, the reported gap stays small whatever the tolerance says.
   :keywords: MIP relative optimality tolerance, gap, incumbent, best bound, branch and bound, CPLEX status file, MIP display, CallbackIncumbent, CallbackTime, progress_time_interval

Setting ``MIP Relative Optimality Tolerance`` to 10% and still getting a final gap of 0.02% looks like the option
being ignored. It is not.

.. seealso::

   * :doc:`../172/172-use-stop-criteria`
   * :doc:`../903/903-diagnosing-terminated-by-solver-large-mip`

What the Tolerance Actually Says
---------------------------------

It is an **upper bound** on the gap the solver is permitted to stop at - not a target it aims for. Nothing in it
asks the solver to go looking for a *worse* solution in order to finish sooner.

So if branch-and-bound finds only one integer feasible solution during the whole search, and that incumbent
happens to sit close to the best bound, the reported gap is the gap of the solution it has. A tolerance of 10%
permitted an earlier stop; there was never a moment at which stopping earlier was possible.

For reference, the gap is

.. code-block:: none

    Gap (%) = |Incumbent - BestBound| / |Incumbent| * 100

with ``Incumbent`` the objective of the best integer solution so far and ``BestBound`` the relaxation bound.

Seeing What the Solver Did
---------------------------

The question to answer is how many incumbents were found and at what gap. Two ways.

**The status file** is the direct one. Set the Solvers General option ``Solver listing messages`` to ``All`` and
the CPLEX option ``MIP display`` to ``Display each nth node``. The status file in the log folder then lists every
incumbent found and its gap at that point, which settles it: one incumbent at a small gap, or several with the
solver stopping at the first one inside your tolerance.

**A callback log** is the repeatable one, for tracking this across runs. Sample
``MathProgram.Incumbent`` and ``MathProgram.BestBound`` from either callback:

.. code-block:: aimms

    ! fired at a fixed interval, set by option progress_time_interval
    MathProgram.CallbackTime      := 'pr_recordGap';

    ! fired whenever a new incumbent is found
    MathProgram.CallbackIncumbent := 'pr_recordGap';

Storing both values against a sample index gives the gap over time, which shows whether the search spent its time
improving the bound or improving the solution - and those call for different responses.

What Follows From It
---------------------

If the model produces one incumbent early and then spends its time closing the bound, raising the tolerance will
not shorten the solve. What shortens it is a time limit, or a formulation that gives the bound less distance to
travel.
