A Constraint's Unit Rescales Its Shadow Price
=============================================

.. meta::
   :description: A shadow price is expressed per unit of the constraint's own declared Unit, not of the variable's base unit, so changing a constraint from kg to ton multiplies the reported marginal by 1000 without any change to the model's economics.
   :keywords: shadow price, Unit attribute, constraint, marginal value, base unit, kg, ton, ShadowPrice property, conversion factor, sensitivity

Does the unit declared on a constraint affect the shadow price it reports? Yes - by exactly the conversion factor,
which makes a shadow price hard to interpret without checking the ``Unit`` attribute first.

.. seealso::

   * `Constraint levels, bounds and marginals <https://documentation.aimms.com/language-reference/optimization-modeling-components/variable-and-constraint-declaration/constraint-declaration-and-attributes.html#constraint-levels-bounds-and-marginals>`__
   * :doc:`../937/937-shadow-price-sensitivity-to-rhs`

The Experiment
---------------

.. code-block:: aimms

    Variable v_x {
        Range : free;
        Unit  : kg;
    }

    Constraint c_limitX {
        Unit       : ton;
        Property   : ShadowPrice;
        Definition : v_x <= 5[kg];
    }

    Variable v_obj {
        Range      : free;
        Unit       : kg;
        Definition : v_x;
    }

The base unit of Mass here is ``kg``.

With ``c_limitX``'s unit as ``kg``, the shadow price comes back as **1**: one more kg of right-hand side buys one
more unit of objective.

Change only that unit to ``ton`` and solve again. The shadow price is **1000**.

Which Is Correct
-----------------

Both. The shadow price is expressed *per unit of the constraint's declared unit*, so the second reads "one more
**ton** of right-hand side buys 1000 more units of objective" - the same economics, stated per a unit a thousand
times larger.

Nothing about the model changed. Only the unit in which the marginal is quoted.

Why This Is Worth Knowing
--------------------------

Because the failure mode is silent and looks substantive. A shadow price of 1000 where you expected 1 reads as a
model error, or as a genuine difference between two model versions, when it can be a unit declaration someone
changed for readability.

When comparing shadow prices - across constraints, across versions, or against a hand calculation - check the
``Unit`` attribute of each constraint before concluding anything from the numbers. Two constraints on the same
physical quantity with different declared units are not directly comparable.
