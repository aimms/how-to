A Recurrence With Several Conditional Branches
==============================================

.. meta::
   :description: When the update rule for the next period depends on which of several conditions holds, each branch gets a binary and a set of indicator constraints - with a sum forcing exactly one branch, and an epsilon standing in for the strict inequalities AIMMS does not allow.
   :keywords: indicator constraint, ActivatingCondition, recurrence, binary variable, mutually exclusive branches, strict inequality, epsilon, exactly one, piecewise

A variable's value in the next period follows one of several rules, and which one applies depends on the current
period's values - ``v_qur(t+1)`` differing according to whether ``v_gpv(t) >= p_load(t)`` and whether
``v_qur(t) <= p_qMin(t)``, over as many as five combinations.

This is the conditional-constraint problem repeated per branch.

.. seealso::

   * :doc:`../904/904-linearizing-conditional-logic-in-a-mip`: the single-branch case and the Big-M alternatives.

One Binary per Branch
----------------------

Each branch gets a binary, and each of its conditions and its consequence becomes an indicator constraint on that
binary:

.. code-block:: none

    v_bv1(t) = 1  ->  v_qur(t+1) = v_qur(t) + v_qp(t)      ! the rule
    v_bv1(t) = 1  ->  v_gpv(t) >= p_load(t)                ! the conditions that select it
    v_bv1(t) = 1  ->  v_qur(t) <= p_qMin(t)

Note what this does: it does not test the conditions and then pick a branch. It asserts that *if* the solver
selects this branch, both the conditions and the rule hold. The solver is left to find the branch whose conditions
are satisfiable.

Repeat per branch, each with its own binary, conditions and rule.

Exactly One Branch
-------------------

Nothing so far prevents zero branches, or two. Force one:

.. code-block:: aimms

    Constraint OneBranchPerPeriod {
        IndexDomain : t;
        Definition  : sum( i_branch, v_bv(i_branch,t) ) = 1;
    }

Without this the model is free to satisfy no branch at all, which makes the recurrence unconstrained rather than
infeasible - a failure that is hard to spot because the model still solves.

Strict Inequalities
--------------------

AIMMS does not support strict ``>`` or ``<`` outside constraint programming, and the complementary condition of a
branch is usually strict. Use an epsilon:

.. code-block:: none

    v_bv2(t) = 1  ->  v_gpv(t) <= p_load(t) - p_eps
    v_bv2(t) = 1  ->  v_qur(t) >= p_qMin(t) + p_eps

The epsilon leaves a gap in which no branch's conditions hold, so it has to be small relative to the quantities
involved - and not so small that it is lost in the solver's own feasibility tolerance. Both failures are silent,
which makes this the value to check when the model reports infeasible for no visible reason.

.. warning::
   Indicator constraints are supported by CPLEX, Gurobi and ODH-CPLEX only. On other solvers each branch needs a
   Big-M formulation instead - see :doc:`../904/904-linearizing-conditional-logic-in-a-mip`.
