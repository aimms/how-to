Uncertain Parameters With Conditional or Iterative Logic
========================================================

.. meta::
   :description: Five separate things go wrong when a model mixes uncertain parameters with if-then-else or while logic in constraints, starting with the fact that declaring a parameter uncertain does nothing on its own.
   :keywords: uncertain parameter, robust optimization, GenerateRobustCounterpart, adjustable variable, ord, comparing elements different sets, while loop, if-then-else, BARON, equality constraint

Robust Optimization and conditional logic in constraints interact badly in several unrelated ways. Each of these has
its own cause and its own fix.

.. seealso::

   * `Robust optimization <https://documentation.aimms.com/language-reference/optimization-modeling-components/robust-optimization/index.html>`__

1. Declaring a Parameter Uncertain Does Nothing by Itself
---------------------------------------------------------

Without a Robust Counterpart, an uncertain parameter is solved as an ordinary fixed parameter. The declaration alone
changes nothing about the model that gets solved:

.. code-block:: aimms

    GMP::Instance::GenerateRobustCounterpart( mp_myProgram, ... );

This is the first thing to check when robustness appears to have no effect, because there is no warning: the model
solves, and the answer is simply the nominal one.

2. "Comparing elements of different sets is ambiguous"
------------------------------------------------------

Comparing two indices from different sets directly - ``p < m`` where each comes from its own set - raises this.
Compare positions instead:

.. code-block:: aimms

    (p,m,t) | ord(m) < ord(t)

Where the comparison is deliberate and safe, the option ``warning_comparing_elements_different_sets`` silences it -
but ``ord`` is usually the honest fix, since the warning is pointing at a real ambiguity about what the comparison
means.

3. A while Loop Cannot Appear in a Constraint Definition
---------------------------------------------------------

``while`` is execution-flow syntax and a ``Definition`` is an algebraic expression. Any iterative pre-computation has
to happen in a procedure beforehand, writing its result into a parameter, leaving the constraint a plain expression.

4. A Variable in an if-then-else Condition Breaks Some Solvers
---------------------------------------------------------------

When the *condition* of an ``if-then-else`` inside a constraint depends on a decision variable, the constraint becomes
disjunctive and the problem becomes an MINLP. BARON rejects it outright.

Reformulate as an indicator constraint or a Big-M formulation - see
:doc:`../904/904-linearizing-conditional-logic-in-a-mip`. This is worth doing even where the solver accepts it,
for the reasons that article gives.

5. An Equality Constraint Needs an Adjustable Variable
-------------------------------------------------------

Generating a Robust Counterpart for an **equality** constraint containing an uncertain parameter fails unless either a
non-adjustable variable multiplies the uncertain parameter, or an adjustable variable depends on it.

This is a genuine modelling requirement rather than a limitation to work around: an equality that must hold for every
realisation of an uncertain parameter, with nothing free to adjust, generally cannot.

.. spelling:word-list::

   realisation
   disjunctive
