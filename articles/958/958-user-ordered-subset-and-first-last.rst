A User-Ordered Subset, and Where first() Still Betrays It
=========================================================

.. meta::
   :description: OrderBy user makes a subset follow the sequence its data was assigned in, but first and last were observed still returning the ascending-order elements; element parameters holding the element expressions are what reliably worked.
   :keywords: OrderBy user, subset, first, last, element function, card, element parameter, production route, constraint, ordering

A subset iterates in ascending order of its parent set by default, whatever order its data was populated in. For a
production route - SMD, then AOI, then REW - that is the wrong order, and a constraint like
``v_x(i,j) >= v_x(i,j-1) + p_dur(i,j-1)`` built over it is quietly wrong.

.. seealso::

   * :doc:`../957/957-why-set-element-order-changes`
   * :doc:`../935/935-looping-a-set-in-reverse`

Getting the Order Right
------------------------

Set the subset's ``OrderBy`` attribute to ``user``. Constraints referencing the subset then follow the sequence the
data was assigned in rather than the parent set's ascending order.

Where first() Does Not Follow
------------------------------

With ``OrderBy: user`` in place, ``first( j in s_route(i) )`` and ``last( j in s_route(i) )`` were observed still
returning the **ascending**-order first and last elements, not the user-order ones. That is not what step one leads
you to expect, and it is the part of this worth knowing in advance.

Writing the position out explicitly, inline in the constraint, did not help either:

.. code-block:: aimms

    element( s_route(i), 1 )                       ! still ascending order
    element( s_route(i), card( s_route(i) ) )

What Worked
------------

Putting the same expressions in **element parameters** and referencing those in the constraint:

.. code-block:: aimms

    ElementParameter ep_firstJob {
        IndexDomain : i;
        Range       : s_jobs;
        Definition  : element( s_route(i), 1 );
    }

    ElementParameter ep_lastJob {
        IndexDomain : i;
        Range       : s_jobs;
        Definition  : element( s_route(i), card( s_route(i) ) );
    }

Confirmed working on AIMMS 4.91.

.. note::
   The difference between the inline expression and the element parameter holding the same expression is
   version-dependent behavior rather than documented semantics. Test it on your own version rather than assuming
   either form - and if the inline form works for you, there is no reason to add the parameters.

The general lesson is worth keeping even if the specific discrepancy is fixed in a later release: when a custom
ordering matters to a constraint, verify what the first and last elements actually resolve to rather than trusting
that ``OrderBy`` reached every function that reads the set.
