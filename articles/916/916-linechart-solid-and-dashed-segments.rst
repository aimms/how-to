Draw Part of a Line Solid and Part Dashed
=========================================

.. meta::
   :description: A line is drawn as one object, so one identifier cannot be part solid and part dashed; splitting the data into two identifiers over the same period set gives history-versus-forecast styling.
   :keywords: line chart, dashed line, stroke-dasharray, annotation, historical versus forecast, split identifier, area chart limitation, WebUI CSS

Marking the forecast half of a line differently from the historical half is a common request, and changing an
annotation partway along a single identifier does not achieve it. A line is drawn as one connected object -
unlike points, bars or wedges, which are drawn per value - so it takes one style for its whole length.

The way round it is to make the two halves two identifiers.

.. seealso::

   * `Line Chart Widget <https://documentation.aimms.com/webui/line-chart-widget.html>`__
   * `Data-Dependent Styling <https://documentation.aimms.com/webui/css-styling.html#data-dependent-styling>`__

Splitting the Data
-------------------

Define two identifiers over the same period set, each restricted to its own stretch of it - by index domain,
or simply by leaving the other periods empty. ``p_history`` for past periods, ``p_forecast`` for the current
and future ones. Give each its own annotation, then style them:

.. code-block:: css

    .annotation-solid {
        stroke: black !important;
    }

    .annotation-dash {
        stroke: blue !important;
        stroke-dasharray: 2;
    }

    circle.annotation-solid {
        fill: black !important;
    }

    circle.annotation-dash {
        fill: blue !important;
    }

The ``circle`` rules matter as much as the line rules: without them the markers keep the default color and
the two halves look inconsistent even though the lines are right.

Closing the Gap
----------------

The two lines will not meet. Each stops at its own last period, leaving a visible break at the transition.

Set the first value of ``p_forecast`` equal to the last value of ``p_history`` so they share that point. The
overlap of one period is what joins them.

Letting the User Choose
------------------------

Nothing here requires the split to be fixed. Driving each identifier's annotation from a selection table
rather than hard-coding ``solid`` and ``dash`` lets the user decide at runtime which stretch is emphasized -
useful when the interesting boundary is not always "today".

.. note::
   Extending this to shade the area under the line does not fully work. With **Show Area** on, the annotation
   of only the *first* identifier in the widget's contents is respected; later ones fall back to the default.
   That is a product limitation rather than something CSS can reach.
