Which Index Colors a Bar Chart
==============================

.. meta::
   :description: The Bar Chart picks the index that drives color by a fixed heuristic over the pivot, which is why coloring can change with the data; this explains the rule and how to override it with your own annotation.
   :keywords: bar chart, color index, Mod16Ord, annotation, AnnotationsIdentifier, pivot, grouped, stacked, sparse data, cardinality

A bar chart whose index domain covers three indices uses exactly one of them to decide color, and *which*
one can change as the data changes. That is not a defect, but it surprises people. It follows from a fixed
heuristic.

.. seealso::

   * `Data Coloring and Palettes <https://documentation.aimms.com/webui/data-coloring-and-palettes.html>`__
   * `Bar Chart Widget <https://documentation.aimms.com/webui/bar-chart-widget.html>`__

The Rule
---------

Color comes from CSS classes such as ``Mod16Ord5``, assigned by the ordinal position of a set element and
mapped onto the active palette. The Bar Chart chooses the index supplying that position in this order:

#. the last index in the **grouped** part of the pivot, if that part holds more than one entry;
#. otherwise the last index in the **stacked** part, again only if it holds more than one entry;
#. otherwise the last index in the **header** part.

The "more than one entry" condition is deliberate. With a single entry, color is not distinguishing
anything, so the widget looks further down the list for an index that does.

Why It Appears to Change on Its Own
------------------------------------

Two situations move the choice without anyone touching the pivot.

**Slicing removes an index.** Fixing an index to an element, or slicing it to an element parameter, takes it
out of the widget altogether - so it can no longer drive color.

**Sparse data collapses cardinality.** If only one product currently carries non-default values, the product
index effectively has one entry and is skipped by the rule above. Color then falls to the next index in the
priority order - day, say - even though product was the intended differentiator. Load data for a second
product and the coloring changes.

Taking Control
---------------

Rather than arranging the pivot to satisfy the heuristic, state the intent directly. Add a string parameter
as an ``AnnotationsIdentifier`` on the chart's identifier:

.. code-block:: aimms

    StringParameter sp_productColour {
        IndexDomain : (i_product);
        Definition  : FormatString( "custom-%e", i_product );
    }

Every bar for that product then carries ``annotation-custom-product1``, whatever the heuristic would have
chosen, and the colors are yours to set:

.. code-block:: css

    .annotation-custom-product1 { fill: #4C72B0; }
    .annotation-custom-product2 { fill: #DD8452; }

.. warning::
   Do not have your annotation emit the built-in ``Mod16Ord<n>`` class names. Those are added to the same
   elements by the widget itself, and the two collide. Route custom coloring through your own annotation
   class and your own CSS.

.. note::
   The Combination Chart has an explicit color-index option, letting you name the driving index in the
   widget settings with no annotation at all. Check whether that option has since been extended to the Bar
   Chart - if it has, prefer it to the annotation above.
