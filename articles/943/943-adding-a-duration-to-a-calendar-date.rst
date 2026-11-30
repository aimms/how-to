Adding a Duration to a Calendar Date
====================================

.. meta::
   :description: Adding a Unit-tagged duration parameter to a Calendar element parameter produces a date centuries out, because the parameter holds its value in the quantity's base unit; MomentToString with an explicit unit is the way to do it.
   :keywords: Calendar, element parameter, Unit attribute, base unit, MomentToString, timeslot, day, second, conversion, .Unit suffix

This looks right and is not:

.. code-block:: aimms

    ep_firstDay      := '2020-01-01';
    p_lengthOfPeriod := 1 [day];

    ep_lastDay := ep_firstDay + p_lengthOfPeriod;      ! expecting '2020-01-02'

The result is ``'2256-07-22'``.

.. seealso::

   * `Calendars <https://documentation.aimms.com/language-reference/advanced-language-components/time-based-modeling/calendars.html>`__
   * `Units of measurement <https://documentation.aimms.com/language-reference/advanced-language-components/units-of-measurement/index.html>`__

Why
----

A parameter carrying a ``Unit`` stores its value in the **base unit** of that quantity, and arithmetic happens on
the stored value.

If the quantity's base unit is ``[s]``, with the conversion ``day -> s : # -> # * 86400``, then ``1 [day]`` is held
internally as ``86400``. A Calendar element parameter is a timeslot count. Adding the two adds 86,400 timeslots -
86,400 days - which lands a little over 236 years later.

Nothing is wrong with either value. The addition is simply not the operation it looks like.

The Fix
--------

Use :any:`MomentToString`, which takes the unit to interpret the elapsed value in as an explicit argument:

.. code-block:: aimms

    sp_lastDay := MomentToString( "%c%y-%m-%d", [day], "2020-01-01 00:00:00", p_lengthOfPeriod );

Two Things That Are Easy to Get Wrong
--------------------------------------

**The unit argument needs its brackets.** Referencing the parameter's own unit is possible, but it must be written
as a unit literal:

.. code-block:: aimms

    sp_lastDay := MomentToString( "%c%y-%m-%d", [p_lengthOfPeriod.Unit],
                                  "2020-01-01 00:00:00", p_lengthOfPeriod );

Without the square brackets:

.. code-block:: none

    The second argument of intrinsic function "MomentToString" is not a time unit.

**Hard-coding the unit is usually clearer than reusing ``.Unit``.** That argument says which unit the *elapsed*
value should be read in - it does not have to match what the parameter was declared with, and it is not
automatically kept in step with it.

So if someone later changes ``p_lengthOfPeriod``'s declared unit from ``[day]`` to ``[week]``, the version passing
``[p_lengthOfPeriod.Unit]`` silently starts interpreting the value as weeks. Writing ``[day]`` explicitly keeps the
interpretation where the code says it is.
