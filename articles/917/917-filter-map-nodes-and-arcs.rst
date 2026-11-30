Let Users Filter Map Nodes and Arcs
===================================

.. meta::
   :description: The Map widget has no filter tab, so end-user filtering is built by driving the widget's indices from a subset that a multiselect controls, with arcs following the node selection.
   :keywords: map widget, filtering, multiselect, subset, index domain, binary parameter, arcs, nodes, uponchange, WebUI

The Map widget has no filter tab - the option was removed from widgets generally. End-user filtering is built
instead by pointing the widget at a *subset* and letting a multiselect decide what goes in it.

.. seealso::

   * `Map Widget <https://documentation.aimms.com/webui/map-widget.html>`__
   * :doc:`../400/400-arcs-and-nodes`

Filtering the Nodes
--------------------

Starting from a set of locations ``s_locs`` with indices ``i_loc``, ``i_locFrom`` and ``i_locTo``, a distance
parameter ``p_dist(i_locFrom, i_locTo)``, coordinates ``p_lat(i_loc)`` and ``p_lon(i_loc)``, and a table and
map both showing them:

#. Add a binary parameter ``bp_locSel(i_loc)``, initialized to 1 everywhere.
#. Put it on a **multiselect** widget, so the user selects and deselects locations.
#. Define the subset it drives, with its own indices:

   .. code-block:: aimms

       Set s_selLocs {
           SubsetOf : s_locs;
           Index    : i_selLoc, i_selLocFrom, i_selLocTo;
           Definition : { i_loc | bp_locSel(i_loc) };
       }

#. In the map, change every identifier's index from ``i_loc`` to ``i_selLoc``.
#. In the table, change ``i_locFrom`` and ``i_locTo`` to ``i_selLocFrom`` and ``i_selLocTo``.

The widgets now show only what the subset contains. Nothing about the underlying data changed.

Arcs Following the Nodes
-------------------------

Arcs filter by the same mechanism. Where the distance data is symmetric, drawing only one half of it avoids
doubled arcs:

.. code-block:: aimms

    p_distH(i_locFrom, i_locTo) := p_dist(i_locFrom, i_locTo) | ord(i_locFrom) > ord(i_locTo);

Bind the map's arc data to ``p_distH`` indexed by ``i_selLocFrom`` and ``i_selLocTo`` - the selected-subset
indices from above - and the arcs follow the node selection with no further work.

Selecting Arcs Directly
------------------------

Where the arcs themselves are the thing to filter, and are meaningful enough to name:

#. Define an arc set ``i_arc`` whose elements - ``mountainView``, ``seaView``, ``lakeView`` - each map to a
   ``(i_locFrom, i_locTo)`` pair.
#. Add ``bp_arcSel1(i_arc)`` and put it on a table or multiselect.
#. Annotate ``bp_arcSel1`` with an
   `uponchange procedure <https://documentation.aimms.com/webui/widget-options.html#webui-uponchangeprocedure>`__
   that propagates the choice into the underlying ``bp_arcSel(i_locFrom, i_locTo)``.
#. Feed the map from the filtered result:

   .. code-block:: aimms

       bp_shownArcs(i_locFrom, i_locTo) := p_distH(i_locFrom, i_locTo) | bp_arcSel(i_locFrom, i_locTo);

The user then controls both which nodes are drawn and which arcs, with no filter tab involved.
