Derive an "Is It Running?" Indicator With a Window Sum
======================================================

.. meta::
   :description: How to derive a binary indicator marking every period in which a job is running, from a start-time binary variable and a known duration, using only linear constraints and a fixed-width window sum.
   :keywords: scheduling, binary indicator, window sum, start time variable, activity length, linear formulation, out of range index, machine shop scheduling, MIP

A scheduling model often has a binary variable marking *when* something starts, and needs a second binary
variable marking *every* period in which it is running. This article derives the second from the first with
linear constraints only, so the model stays a plain MIP.

Take ``v_startOrder(i, o, i_hc)``, equal to 1 when order ``o`` starts on machine ``i`` in time bucket
``i_hc``, and a known duration ``p_activityLength(i, o)``. The goal is

.. code-block:: none

    v_isRunning(i, o, i_hc) = 1   if order o is running on machine i at time i_hc, 0 otherwise

so that with a duration of 3 and a start at bucket 1, the indicator reads 1 at buckets 1, 2 and 3 and 0
everywhere else.

.. seealso::

   * :doc:`../904/904-linearizing-conditional-logic-in-a-mip`: indicator constraints and the Big-M patterns
     this technique is an alternative to.

Why the Obvious Formulation Fails
----------------------------------

The tempting approach is a sum whose *condition* refers to the start-time variable - something along the
lines of "sum over the buckets between ``v_startOrder`` × bucket and ...". A decision variable cannot appear
in the condition of a sum, because the condition has to be resolvable while the mathematical program is being
generated, before any variable has a value. Using a variable-scaled index this way produces the error

.. code-block:: none

    There is no operation defined for operator "*" with arguments of data type numeric and data type element

The Window Sum
---------------

Define the indicator instead as the sum of the start-time variable over a **fixed-width window** of
preceding buckets, the width being the duration. The window bounds use only parameters, never variables:

.. code-block:: aimms

    Constraint DefIsRunning {
        IndexDomain : (i, o, i_hc);
        Definition  : sum( i_hc2 | ( i_hc2 >= i_hc - p_activityLengthM1(i,o) ) and
                                   ( i_hc2 <= i_hc ),
                           v_startOrder(i, o, i_hc2) )
                      = v_isRunning(i, o, i_hc);
    }

where ``p_activityLengthM1`` is ``p_activityLength - 1``, because the window includes the starting bucket
itself. The indicator at ``i_hc`` is 1 exactly when a start fell within the preceding ``p_activityLength``
buckets. Since only one start can occur in that window for a given order, the sum is naturally 0 or 1.

The time-bucket set has to be declared ``SubsetOf: Integers`` for arithmetic such as
``i_hc - p_activityLengthM1(i,o)`` to be valid directly on the index.

Windows That Run Off the Start of the Horizon
----------------------------------------------

For buckets near the beginning of the horizon, ``i_hc - p_activityLengthM1(i,o)`` computes an index value
before the first bucket. AIMMS does not report this - the out-of-range reference is silently excluded from
the sum - so the window is quietly shorter than intended for early buckets and the count comes out wrong.

Compensate by shifting the lower bound back into range whenever it would fall outside:

.. code-block:: aimms

    ! p_compensateOutOfBound(i,o,i_hc) = how far the naive lower bound overshoots the first bucket.
    ! With i_hc = 2 and p_activityLengthM1 = 4 the naive bound is 2-4 = -3, three buckets out of
    ! range, so the parameter is 3 here and 0 wherever the window fits.

    Constraint DefIsRunning {
        IndexDomain : (i, o, i_hc);
        Definition  : sum( i_hc2 | ( i_hc2 >= i_hc + p_compensateOutOfBound(i,o,i_hc)
                                             - p_activityLengthM1(i,o) ) and
                                   ( i_hc2 <= i_hc ),
                           v_startOrder(i, o, i_hc2) )
                      = v_isRunning(i, o, i_hc);
    }

Choosing the Relational Operator
---------------------------------

The operator closing the constraint decides what is actually enforced:

``=``
    The indicator mirrors the window sum exactly, in both directions. This is almost always what is wanted.

``>=``
    Forces the indicator to 1 when the window sum is 1, but leaves it free when the window sum is 0. Without
    an objective term pushing it down, the solver may set it to 1 unnecessarily.

``<=``
    The mirror image: forces the indicator to 0 when the window sum is 0, but leaves it free when the window
    sum is 1.

Writing ``=`` directly is also no less efficient than combining ``>=`` and ``<=`` as two constraints -
solvers generally detect that pair and simplify it to the equality anyway, so the single equality is both
clearer and tighter.

.. spelling:word-list::

   linearizing
