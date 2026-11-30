Linearize Conditional Logic in a MIP
====================================

.. meta::
   :description: Patterns for expressing conditional and non-linear logic in a linear model - indicator constraints, Big-M formulations for max and for switching between expressions, binary lookup tables, minimax objectives - and the products that cannot be linearized at all.
   :keywords: Big-M, indicator constraint, ActivatingCondition, linearization, minimax, binary variable, lookup table, bilinear, MIQCP, BARON, conditional constraint

A decision variable may not appear in the condition of an ``if``, a ``sum``, or a ``for``. This is not a
style rule: a condition has to be resolvable while the mathematical program is being generated, and a
variable's value only exists after the solve. Writing one anyway produces a compile error - often an
unhelpful one, such as

.. code-block:: none

    There is no operation defined for operator "*" with arguments of data type numeric and data type element

The consequence is that "if this variable exceeds that one, then this equation must hold" needs a different
formulation. This article collects the patterns for doing that, from the ones AIMMS supports directly to the
Big-M formulations you write yourself, and ends with the case where no linear formulation exists.

.. seealso::

   * :doc:`../905/905-production-indicator-via-window-sum`: a worked scheduling application of these ideas.
   * `Indicator constraints, lazy constraints and cut pools <https://documentation.aimms.com/language-reference/optimization-modeling-components/variable-and-constraint-declaration/constraint-declaration-and-attributes.html#indicator-constraints-lazy-constraints-and-cut-pools>`__: the language reference for the mechanism used below.

Indicator Constraints: Let the Solver Pick the Branch
------------------------------------------------------

When the model needs "if a condition holds, force this equation", introduce a binary variable that
*represents* which branch is active, and attach each branch's equation to it through the constraint's
``ActivatingCondition``. The solver then chooses the branch.

Take a battery that charges when demand exceeds generation and discharges otherwise. The natural but
illegal formulation is ``if Demand(t) - Generator(t) >= 0 then ... else ... endif``. With a binary mode
variable ``b(t)`` it becomes four indicator constraints - two per mode, one fixing the condition and one
fixing the equation:

.. code-block:: aimms

    Constraint ChargeMode {
        IndexDomain         : t;
        Property            : IndicatorConstraint;
        ActivatingCondition : b(t) = 1;
        Definition          : Demand(t) - Generator(t) >= 0;
    }

    Constraint ChargeBalance {
        IndexDomain         : t;
        Property            : IndicatorConstraint;
        ActivatingCondition : b(t) = 1;
        Definition          : Battery(t) = Battery(t-1) * (1 - p_selfDischarge) +
                              ( Demand(t) - Generator(t) ) * p_effInverter * p_effBattery;
    }

    Constraint DischargeMode {
        IndexDomain         : t;
        Property            : IndicatorConstraint;
        ActivatingCondition : b(t) = 0;
        Definition          : Demand(t) - Generator(t) <= 0;
    }

    Constraint DischargeBalance {
        IndexDomain         : t;
        Property            : IndicatorConstraint;
        ActivatingCondition : b(t) = 0;
        Definition          : Battery(t) = Battery(t-1) * (1 - p_selfDischarge) +
                              ( Demand(t) - Generator(t) ) / p_effInverter;
    }

With ``b(t) = 1`` the charging pair is enforced and the discharging pair is ignored, and the other way round
for ``b(t) = 0``. The same shape covers mode selection, on/off equipment states and inventory switching
logic generally.

.. warning::

   Indicator constraints are supported by **CPLEX, Gurobi and ODH-CPLEX only**. On any other solver the
   pattern is unavailable and one of the Big-M formulations below has to be used instead.

Big-M: Switching Between Two Linear Expressions
------------------------------------------------

For the specific case of choosing between two linear expressions of the same variable - ``P = A*Y`` when a
binary ``R`` is 1 and ``P = B*Y`` when it is 0 - a Big-M formulation with four constraints does the job
without indicator constraints:

.. code-block:: aimms

    P >= A*Y + (R-1)*M ;
    P <= A*Y + (1-R)*M ;
    P >= B*Y - R*M     ;
    P <= B*Y + R*M     ;

With ``R = 1`` the first two constraints collapse to ``P = A*Y`` exactly while the last two are slack; with
``R = 0`` the roles reverse. ``M`` has to be large enough that the slack pair really is non-binding, given
the ranges of ``A``, ``B`` and ``Y`` - but no larger, since oversized values of ``M`` weaken the relaxation
and introduce numerical trouble.

Big-M: The Positive Part, ``Q = max(A-B, 0)``
----------------------------------------------

If ``Q`` appears in the objective with a cost that always pushes it down, and has no other effect anywhere
in the model, then

.. code-block:: aimms

    Q >= A - B ;

together with a non-negative range on ``Q`` is enough: the objective drives ``Q`` down to exactly
``max(A-B, 0)``.

That reasoning breaks as soon as a larger ``Q`` could reduce some cost elsewhere, directly or through
another constraint. Then the objective no longer pins ``Q`` down and it can settle on any larger feasible
value. Given known bounds ``L <= A-B <= U``, one binary variable ``b`` and four constraints fix ``Q``
regardless of what the objective is doing:

.. code-block:: aimms

    Q >= A - B                 ;
    Q <= A - B + (U-L) * b     ;
    Q >= 0                     ;
    Q <= (U-L) * (1-b)         ;

If ``A > B`` then ``b`` is forced to 0 and ``Q = A - B``; if ``A < B`` then ``b`` is forced to 1 and
``Q = 0``; if ``A = B`` either value of ``b`` gives ``Q = 0``.

Nested ``min``/``max`` layers compose - each one needs its own binary variable and its own bounds - but each
layer is also an opportunity to omit one of its two Big-M constraints and get a subtly wrong model. Validate
each layer on its own before combining them.

A Discrete Lookup Table Between Two Variables
----------------------------------------------

Sometimes one variable has to take a specific value depending on the value of another, over a small fixed
list of pairs: if ``b`` is 5 then ``a`` must be 1.8, if ``b`` is 2 then ``a`` must be 1.3, and so on. An
``if-then-else`` in ``a``'s ``Definition`` would work but makes the model non-linear, giving up guaranteed
global optimality.

The linear alternative is one binary variable per row of the table. Rather than hard-coding one variable per
row, index them over a set of options:

.. code-block:: aimms

    Set s_options {
        Index      : i_o;
    }
    Parameter p_bValue {
        IndexDomain : i_o;
    }
    Parameter p_aValue {
        IndexDomain : i_o;
    }
    Variable v_select {
        IndexDomain : i_o;
        Range       : binary;
    }

    Constraint SelectExactlyOne {
        Definition : sum( i_o, v_select(i_o) ) = 1;
    }
    Constraint DefB {
        Definition : b = sum( i_o, p_bValue(i_o) * v_select(i_o) );
    }
    Constraint DefA {
        Definition : a = sum( i_o, p_aValue(i_o) * v_select(i_o) );
    }

Exactly one option is active, ``b`` takes that option's value, and ``a`` follows automatically - all through
linear equalities. Adding a row to the table is now a data change rather than a model change.

Minimax: Minimizing the Largest Value
--------------------------------------

"Minimize the worst case across an index" cannot be written by dropping a ``max`` operator into the
objective. Introduce an auxiliary variable constrained to be at least as large as every member of the family,
and minimize that instead:

.. code-block:: aimms

    Variable v_maxOrderInTray {
        IndexDomain : (k,p);
    }

    Constraint DefMaxOrderInTray {
        IndexDomain : (k,p,v);
        Definition  : v_maxOrderInTray(k,p) >= v_orderInTray(k,p,v);
    }

with the objective ``min sum( (k,p), p_multiplicity(k) * v_maxOrderInTray(k,p) )``. Because
``v_maxOrderInTray(k,p)`` must dominate every ``v_orderInTray(k,p,v)`` while the objective pushes it down, it
settles exactly on the maximum over ``v``. The same construction, with ``<=`` and a maximization, gives
maximin.

The reformulation is worth doing even when the model already solves. A ``max()`` inside a variable's
``Definition`` makes that identifier nonlinear, which puts the *whole* model into MINLP territory and onto
GMP-AOA, however linear everything else is. Replacing every such definition with an inequality of this shape can
turn an MINLP back into a plain MIP.

Three things follow from that. A MIP is far easier to analyze for infeasibility than an MINLP. It usually solves
faster. And it returns a global optimum, where AOA on the MINLP returns a local one.

The diagnostic argument matters as much as the speed. AOA's own presolver can report infeasibility before the NLP
solver is called at all, so a log naming CONOPT does not mean CONOPT concluded anything - which makes an
accidentally-nonlinear model unusually hard to debug.

Note that this works precisely because the objective pulls the auxiliary variable towards the bound. If the
auxiliary variable also influences the objective in the opposite direction, use the Big-M positive-part
formulation above instead.

When a Product Cannot Be Linearized
------------------------------------

A product with one binary factor is exactly linearizable through Big-M. A product of **two continuous
variables** - ``x*y = z``, or ``x + y*z = u`` - generally is not. It yields a non-convex quadratically
constrained program that neither CPLEX nor Gurobi can solve directly, and in most cases a global solver such
as BARON is the only reliable option.

Chapter 7.7 of the `AIMMS Optimization Modeling Guide <https://documentation.aimms.com/aimms_modeling.html>`__
describes two partial escapes:

* **Separable form.** Substituting ``u = x - y`` and ``v = x + y`` re-expresses ``x*y`` through squared
  terms, which some solvers handle better than a raw bilinear term. This is an approximation, and it tends
  not to work well when the product sits inside an equality constraint.

* **Replacing the product by a single variable.** This one is exact, but only applies when both variables
  have a non-negative lower bound and one of them appears *only* in products with the other, never in a
  linear term elsewhere in the model.

Neither condition is common, so switching to a global solver is usually the practical answer.

.. spelling:word-list::

   linearizable
   linearization
   linearizations
   maximin
   minimax
   bilinear
   discharging
