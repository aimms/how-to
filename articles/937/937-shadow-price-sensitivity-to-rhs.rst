Map a Shadow Price Against Its Right-Hand Side
==============================================

.. meta::
   :description: A shadow price is only valid near the current basis, so relating it to the right-hand side takes either a solve per step or the RightHandSideRange property, which returns whole intervals of constant shadow price from one solve.
   :keywords: shadow price, right-hand side, RightHandSideRange, sensitivity analysis, basis, ShadowPrice, binding constraint, infeasible, interval

For a constraint ``x + y <= c`` with shadow price ``SP``, one solve gives ``SP`` at the current ``c`` and nothing
about how it behaves as ``c`` moves.

Neither AIMMS nor the solvers expose that relationship directly, and for a reason: a shadow price is only valid in
the neighborhood of the current basis. Getting the full picture means finding out where the basis changes.

.. seealso::

   * `The ShadowPriceRange property <https://documentation.aimms.com/language-reference/optimization-modeling-components/variable-and-constraint-declaration/constraint-declaration-and-attributes.html>`__

The Direct Way: Step and Resolve
---------------------------------

Nudge ``c`` and solve again, recording the shadow price each time. Two directions, each with its own stopping
condition:

**Downwards**, decreasing ``c`` by a step until the model becomes infeasible. Below that point every smaller ``c``
is also infeasible, so there is nothing further to learn.

**Upwards**, increasing ``c`` until the constraint is no longer binding - until ``x + y`` is strictly below ``c`` in
the solution. Beyond that the shadow price is 0 for every larger ``c``.

Store the tested values in a set and the shadow prices in a parameter over it. This is simple, general, and costs
one solve per step.

The Better Way: RightHandSideRange
-----------------------------------

Setting the ``RightHandSideRange`` property on the constraint makes the solver report, from a **single** solve, the
range of right-hand-side values over which the optimal basis does not change - and therefore over which the shadow
price is constant. The current ``c`` always falls inside it.

That gives an interval rather than a point, and the intervals are what the relationship is made of. Collect them as:

* ``p_intervalLower`` and ``p_intervalUpper`` - the smallest and largest right-hand side in the interval;
* ``p_intervalShadowPrice`` - the constant shadow price across it.

Repeating from a value just outside a known interval extends the map interval by interval, at one solve per
interval rather than one per step.

Which to Use
-------------

``RightHandSideRange`` is the right default: it derives whole intervals where the stepping loop derives single
points, and the step size in the loop is a guess that either wastes solves or steps over a basis change.

The stepping loop earns its place when what you need is not the shadow price but the actual solutions along the way
- when the question is how the plan changes as capacity grows, not just what a unit of capacity is worth.
