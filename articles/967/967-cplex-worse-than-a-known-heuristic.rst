When CPLEX Returns Worse Than a Known Heuristic
===============================================

.. meta::
   :description: A MIP that solves correctly on small instances and returns a worse-than-heuristic answer on large ones is usually numerical; a singular basis in the log is the tell, and a piecewise linear approximation was the root cause in one confirmed case.
   :keywords: numerical issues, singular basis, Scaling Tool, Data Check and Modeling Assistance, Tuning Tool, Big-M, piecewise linear approximation, optimality gap, MIP display, feasibility

A MIP gives an obviously correct answer on small instances and, on a much larger one, returns something worse than
a heuristic you trust - while reporting that it solved to optimality.

Four steps, in this order.

.. seealso::

   * :doc:`../903/903-diagnosing-terminated-by-solver-large-mip`
   * :doc:`../936/936-mip-gap-smaller-than-configured-tolerance`

Step 1: Check the Comparison Is Fair
-------------------------------------

Before concluding the solver is wrong, verify the heuristic solution is actually feasible for **this** formulation -
convert it into the same solution format the model uses and check it against every constraint.

A heuristic built for a slightly different reading of the problem is not a counter-example, and this is the cheapest
of the four steps by a wide margin.

Step 2: Get the Log
--------------------

* Solvers General - ``Solver listing messages`` to ``All``
* CPLEX - ``MIP display`` to ``Nth node + info on node cuts``

The status file lands in the project's ``log`` folder, with the node counts, cut activity and basis status the next
step needs.

Step 3: Look for a Singular Basis
----------------------------------

A **singular basis** reported during the solve is a strong indicator of numerical trouble - typically large matrix
coefficients, from Big-M constants far larger than everything around them or from an indicator-constraint
reformulation.

This is the mechanism behind the symptom: numerical issues can make CPLEX report a solution that is sub-optimal, or
not quite feasible, while terminating normally. The optimality claim is made about the numbers it computed with.

Three things to try:

* **The Scaling Tool** (AIMMS 4.74 and later), under Diagnostic Tools then Math Program Inspector, to improve the
  model's conditioning.
* **CPLEX's** ``Data Check and Modeling Assistance`` **set to** ``Assist``, which surfaces CPLEX's own warnings
  about likely numerical problems.
* **The CPLEX Tuning Tool**, to search for better parameter settings. Run it on a smaller instance first: it
  re-solves the model many times.

Step 4: Look for a Nonlinear Feature Inside the MIP
----------------------------------------------------

If the numerical fixes do not settle it, look for constructs that are numerically fragile at scale rather than
wrong.

In one confirmed case a **Piecewise Linear Approximation** inside the MIP was the cause. Removing it let an instance
that had stalled at a 41% gap solve to full optimality - matching the independently computed heuristic exactly.

That is the shape of this class of bug: the construct is correct, and it degrades both solve time and solution
quality once the instance is large enough for its coefficients to matter.
