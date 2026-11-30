Presolve Will Not Remove Every Redundant Binary
===============================================

.. meta::
   :description: CPLEX presolve strips trivially redundant variables, but not bookkeeping binaries that are linked to a real variable and referenced nowhere else; removing one such pair by hand cut a real unit-commitment model from 157 seconds to 4.
   :keywords: presolve, redundant variable, binary variable, unit commitment, start-up, shut-down, Write cuts, presolved model, random seed, performance variability, MIP

Removing a redundant variable is normally a non-event, because CPLEX's presolve removes it for you. This is the
exception, and it is worth knowing because the effect was a factor of roughly 35 to 40 on a real customer model.

.. seealso::

   * :doc:`../611/611-speed-up-mip-solve`
   * :doc:`../903/903-diagnosing-terminated-by-solver-large-mip`

The Pattern
------------

A unit-commitment model has a binary ``v_u(t)`` per unit for commitment status - 1 online, 0 offline - and two
companion binaries: ``v_su(t)`` for a start-up in period ``t`` and ``v_sd(t)`` for a shut-down. Three constraints
link them:

.. code-block:: aimms

    v_su(t) <= v_u(t)               ;
    v_sd(t) <= 1 - v_u(t)           ;
    v_u(t) - v_u(t-1) = v_su(t) - v_sd(t) ;

This is a standard formulation and there is nothing wrong with it - as long as ``v_su`` and ``v_sd`` are used.

The Redundancy
---------------

If neither appears anywhere else - not in another constraint, not in the objective - they have no bearing on the
solution. They do not even restrict ``v_u(t)``: the third constraint defines them *from* it.

So the two variables and all three constraints can be removed. Where their values are wanted for reporting, they
are recoverable from the solved ``v_u(t)`` afterwards, at no cost to the solve.

What It Was Worth
------------------

Solved five times with different CPLEX ``Random seed`` values, to separate the effect from ordinary
`performance variability <https://orinanobworld.blogspot.com/2015/03/cplex-performance-variability.html>`__:

.. csv-table::
   :header: "Model", "Solve time"
   :widths: 50, 50

   "Original, with ``v_su`` and ``v_sd``", "157 - 235 seconds"
   "Without them and their three constraints", "4.3 - 4.8 seconds"

Confirming Presolve Left Them In
---------------------------------

The natural objection is that presolve should have handled it. It did not, and that is checkable.

Set the CPLEX option ``Write cuts`` to ``Presolved model plus cuts``, together with ``Find fractional root
solution``, and AIMMS prints CPLEX's actual presolved model. Both variables were still in it.

The general lesson is narrow but useful: presolve reliably removes *trivially* redundant variables, and a
bookkeeping binary that is properly linked to a real variable does not look trivial to it. When a model carries
indicator variables that nothing consumes, check for them yourself rather than assuming.

.. spelling:word-list::

   presolve
   presolved
   presolver
