When AOA and MultiStart Are Not Enough
======================================

.. meta::
   :description: Three things to try when Outer Approximation with MultiStart fails on a strongly non-convex MINLP - tightening the nonlinear terms with redundant bounds, removing objective-only variables, and adapting the custom branch-and-bound from the Water Distribution example.
   :keywords: AOA, Outer Approximation, MultiStart, non-convex MINLP, redundant constraints, inline property, branch and bound, Water Distribution, CONOPT, cos

Outer Approximation with MultiStart is the standard answer for a MINLP, and on a strongly non-convex one - a model
with ``cos(x)`` terms in its constraints, say - it can still fail to find a good solution.

Three things are worth trying before concluding the model is out of reach.

.. seealso::

   * `The AIMMS Outer Approximation Algorithm <https://documentation.aimms.com/language-reference/optimization-modeling-components/aimms-outer-approximation-algorithm-for-minlp/index.html>`__
   * `The AIMMS MultiStart Algorithm <https://documentation.aimms.com/language-reference/optimization-modeling-components/advanced-methods-for-nonlinear-programs/the-aimms-multistart-algorithm.html>`__

Bound the Nonlinear Terms More Tightly
---------------------------------------

Add constraints that are mathematically redundant but numerically useful: bounds around the nonlinear terms
themselves.

AOA works by alternating a MIP over outer-approximation cuts with an NLP solve. Tighter bounds on the nonlinear
terms give it better cuts to work with, and better cuts are what convergence depends on. A redundant constraint
costs a row and can save the search entirely.

Substitute Out Objective-Only Variables
----------------------------------------

A variable that appears *only* in the objective, carried purely to hold the value of an expression, adds to the
model's nonlinear footprint for no modeling benefit.

Substitute its definition directly, or mark it ``inline`` so AIMMS does the substitution when generating. Either
way the nonlinear part of the problem gets smaller, which is the one thing that reliably helps AOA.

Note the interaction with bounds: an inline variable's ``Range`` is ignored, so a bound that was doing real work
has to move into a constraint first - see
`Inline variables <https://documentation.aimms.com/language-reference/optimization-modeling-components/variable-and-constraint-declaration/variable-declaration-and-attributes.html>`__.

Take Over the Search
---------------------

For the genuinely hard cases, the **Water Distribution** example project ships a custom branch-and-bound
implementation in ``BB.ams``. It can be adapted and combined with MultiStart, which gives control over the search
that AOA's default outer-approximation strategy does not expose.

This is the largest amount of work of the three, and worth reaching for only once the first two have been tried -
a tighter model helps a custom search as much as it helps AOA.

A Note on the Solver Log
-------------------------

Confusing messages are common here and worth reading carefully. AOA's own presolver can report infeasibility
*before* your chosen NLP solver is called at all, so a log naming CONOPT does not mean CONOPT reached a conclusion.
Check which phase the message came from before acting on it.
