Diagnose Infeasibility With an Irreducible Infeasible Set
=========================================================

.. meta::
   :description: The Math Program Inspector's IIS action names the constraints responsible for an infeasibility, and a constraint listing shows what they actually generated - which is how an initial value missing from a case file gets found.
   :keywords: IIS, Irreducible Infeasible Set, Math Program Inspector, Create Constraint Listing, infeasible, recurrence, initial value, case file, initial data, AIMMS 4.73

A project that used to find a solution and now reports that none exists, with nothing obvious having changed, is
the case IIS is for.

.. seealso::

   * :doc:`../136/136-Infeasible-Unbounded`
   * :doc:`../941/941-case-content-types`

The Two Actions
----------------

In the Math Program Inspector, run **Irreducible Infeasible Set (IIS)** - available from AIMMS 4.73; older versions
have limited support. It names the smallest set of constraints that cannot all hold at once. In one real case:
``Attendants_definition(January)`` and ``Attendants_definition(February)``.

That says where to look, not what is wrong. Follow it with **Create Constraint Listing**, which shows what those
constraints actually generated:

.. code-block:: none

    Attendants(January) = 0
    Attendants(February) - Attendants(January) = -2

Now it is plain: ``Attendants(February)`` is forced to ``-2``, and ``Attendants`` is non-negative. The pair is
genuinely contradictory, and neither constraint is wrong on its own.

What Had Happened
------------------

The model reads ``Attendants('December')`` and ``TraineesHired('November')`` from a data file at the start of
``MainExecution``, giving the recurrence its starting values - 60 and 2.

Driven from a saved case instead, those two values are not present, so the recurrence starts from zero and produces
the impossible chain above.

This is worth noting as a category. A recurrence relation with its initial values supplied from outside the case
will fail this way whenever the loading path changes, and the failure surfaces several periods away from the missing
value.

Two Fixes
----------

**Minimal** - reassign the initial values before the solve:

.. code-block:: aimms

    p_attendants('December')  := 60;
    p_traineesHired('November') := 2;

**Structural** - make the initial values part of the model rather than of the data that happens to be loaded:

.. code-block:: aimms

    Parameter p_initialAttendants {
        IndexDomain : t;
        Definition  : data { December : 60 };
    }

and fold that into the recurrence's definition, adjusting the start period accordingly.

The second is more work and does not depend on how the model was loaded, which is the property that was missing.
