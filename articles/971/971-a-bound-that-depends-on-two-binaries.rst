A Bound That Depends on a Combination of Two Binaries
=====================================================

.. meta::
   :description: Four different upper bounds according to the four combinations of two binaries needs only three indicator constraints, because the least restrictive case falls out of the intersection of the others.
   :keywords: indicator constraint, ActivatingCondition, binary variable, conditional bound, big-M, cumulative sum, auxiliary binary, CPLEX, Gurobi

For an arc ``(i,j)`` with binaries ``v_p(i)`` and ``v_p(j)``, a continuous ``v_a(i,j)``, and parameters
``p_c(i,j)``, ``p_h(i)`` and ``p_h(j)``, four bounds are wanted:

.. csv-table::
   :header: "``v_p(i)``", "``v_p(j)``", "Bound on ``v_a(i,j)``"
   :widths: 15, 15, 70

   "1", "0", "``p_c(i,j) * p_h(j)``"
   "0", "1", "``p_c(i,j) * p_h(i)``"
   "0", "0", "``p_c(i,j) * ( p_h(i) + p_h(j) ) / 2``"
   "1", "1", "``p_c(i,j)``"

.. seealso::

   * :doc:`../904/904-linearizing-conditional-logic-in-a-mip`
   * :doc:`../965/965-multi-branch-conditional-recurrence`

Three Constraints, Not Four
----------------------------

.. code-block:: none

    v_p(i) = 1  ->  v_a(i,j) <= p_c(i,j)*p_h(j)*(1 - v_p(j)) + p_c(i,j)*v_p(j)
    v_p(j) = 1  ->  v_a(i,j) <= p_c(i,j)*p_h(i)*(1 - v_p(i)) + p_c(i,j)*v_p(i)
    v_p(i) = 0  ->  v_a(i,j) <= p_c(i,j)*(p_h(i) + p_h(j))/2*(1 - v_p(j)) + p_bigM*v_p(j)

Each line's left-hand side is the *activating condition*: the inequality is enforced only when it holds.

The fourth case needs no line of its own. With both binaries at 1 the first two constraints both apply and both
reduce to ``v_a(i,j) <= p_c(i,j)``, which is the wanted bound - it is the least restrictive case, and it falls out
as the intersection of the others.

The ``(1 - v_p(j))`` and ``v_p(j)`` terms inside each right-hand side are what let one constraint cover two of the
four combinations: whichever of the pair is active selects the corresponding expression and zeroes the other.

.. warning::
   Indicator constraints are supported by CPLEX, Gurobi and ODH-CPLEX only.

When the Condition Is a Sum
----------------------------

An activating condition has to be a single binary, not an arbitrary expression. So where the condition is really
"has the cumulative sum up to period ``y`` reached 1" -
``sum( y1 | ord(y1) <= ord(y), v_p(i,y1) )`` - that sum cannot go on the left-hand side.

Introduce an auxiliary binary that captures it, constrain that binary to the sum, and use the auxiliary as the
activating condition. The cost is one binary and two constraints per condition; the alternative is a Big-M
formulation of the whole thing, which is larger and numerically worse.
