Test Whether Two Units Measure the Same Thing
=============================================

.. meta::
   :description: Because AIMMS holds units of measurement as data in unit parameters rather than as labels, a question like "is this stream measured by weight or by volume" is answerable in the model - two units are commensurate exactly when their atomic units are equal.
   :keywords: units of measurement, unit parameter, commensurate, AtomicUnit, quantity, base unit, volume, weight, process industry

A recurring question in the process industry: is this stream measured by volume or by weight?

The reason it is answerable in the model rather than by convention is that a unit of measurement in AIMMS is data.
Unit parameters hold units, and units can be compared.

.. seealso::

   * `Units of measurement <https://documentation.aimms.com/language-reference/advanced-language-components/units-of-measurement/index.html>`__

The Data
---------

Three streams and their units:

.. code-block:: aimms

    UnitParameter up_streamUnit {
        IndexDomain : i_stream;
        InitialData : data { a : [kg], b : [ton], c : [m3] };
    }

The Test
---------

Two units are **commensurate** when they measure the same physical dimension - convertible into one another,
whatever their scale. ``kg`` and ``ton`` are commensurate; ``kg`` and ``m3`` are not.

:any:`AtomicUnit` reduces a unit to its fundamental dimensional representation, which makes the test an equality:

.. code-block:: aimms

    Function fnc_isCommensurate {
        Arguments  : (up_a, up_b);
        Range      : binary;
        Body       : {
            fnc_isCommensurate := ( AtomicUnit(up_a) = AtomicUnit(up_b) );
        }
        UnitParameter up_a { Property: Input; }
        UnitParameter up_b { Property: Input; }
    }

Then, per stream:

.. code-block:: aimms

    p_isWeight(i_stream) := fnc_isCommensurate( up_streamUnit(i_stream), up_baseUnitWeight );

``kg`` and ``ton`` both come out commensurate with the weight base unit despite their different scales, because
scale is not part of the atomic representation. ``m3`` does not.

Why Compare Atomic Units Rather Than the Units Themselves
----------------------------------------------------------

Comparing the units directly would answer a different and less useful question - whether they are the same unit,
not whether they measure the same thing. Reducing both to atomic form is what removes the scale factor and the
naming, leaving only the dimension.

That makes the test robust against a data source using ``ton`` where another uses ``kg``, which is exactly the case
the question is usually being asked about.
