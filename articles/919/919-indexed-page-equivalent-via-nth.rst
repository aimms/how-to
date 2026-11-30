Replace WinUI's Indexed Page With Nth
=====================================

.. meta::
   :description: WebUI has no Indexed Page object; the equivalent is a fixed set of widget slots, each sliced to the Nth element of the current selection, so the page follows the selection without a widget per element.
   :keywords: indexed page, WinUI migration, Nth function, element parameter, slicing, widget slots, WebUI, subset, pagination

WinUI's **Indexed Page** repeated one widget definition once per element of a selected index - a graph per
tank in whichever plant the user had chosen, without a page or widget per tank. WebUI has no equivalent
object.

It can be reproduced with a fixed number of widget slots, each bound to the *Nth* element of the current
selection. The count of slots is driven by the largest group, not by the total number of elements, which is
what keeps this practical.

Setting Up
-----------

.. code-block:: aimms

    Set s_plants {
        Index      : i_plant;
        Definition : ElementRange( From: 1, To: 3, Incr: 1, Prefix: "Plant-" );
    }

    Set s_tanks {
        Index      : i_tank;
        Definition : ElementRange( From: 1, To: 9, Incr: 1, Prefix: "Tank-" );
    }

    ElementParameter ep_tanksPlant {
        IndexDomain : i_tank;
        Range       : s_plants;
        Definition  : Nth( i_plant, ceil( ord(i_tank) / card(i_plant) ) );
    }

    Parameter p_usage {
        IndexDomain : (i_tank, i_period);
    }

The Selection, and the Slots
-----------------------------

The user's choice drives a subset:

.. code-block:: aimms

    ElementParameter ep_selectedPlant {
        Range : s_plants;
    }

    Set s_selectedTanks {
        SubsetOf   : s_tanks;
        Index      : i_selectedTank;
        Definition : { i_tank | ep_tanksPlant(i_tank) = ep_selectedPlant };
    }

Then decide the maximum number of tanks any one plant will ever have - four, here - and define one element
parameter per slot:

.. code-block:: aimms

    ElementParameter ep_tank1 { Range: s_selectedTanks; Definition: Nth( i_selectedTank, 1 ); }
    ElementParameter ep_tank2 { Range: s_selectedTanks; Definition: Nth( i_selectedTank, 2 ); }
    ElementParameter ep_tank3 { Range: s_selectedTanks; Definition: Nth( i_selectedTank, 3 ); }
    ElementParameter ep_tank4 { Range: s_selectedTanks; Definition: Nth( i_selectedTank, 4 ); }

    StringParameter sp_tank1 { Definition: ep_tank1; }
    StringParameter sp_tank2 { Definition: ep_tank2; }
    StringParameter sp_tank3 { Definition: ep_tank3; }
    StringParameter sp_tank4 { Definition: ep_tank4; }

The string parameters exist to title the widgets, since a widget title takes a string.

Wiring the Page
----------------

Place one widget per slot and, for each of them, bind the data to ``p_usage(i_tank, i_period)`` and use the
widget's index **slicing** option to slice ``i_tank`` to that slot's element parameter. Set the widget's title
to the matching string parameter.

Changing the plant selection now changes which tank each widget shows, and its title, with one chart
definition per slot rather than per tank.

Practical Details
------------------

**Hide the unused slots.** A plant with fewer tanks than there are slots leaves empty charts behind. Use the
widget visibility option, driven by whether the slot's element parameter is empty.

**Fix the page height.** Give the page a generous fixed height with a scrollbar, so widget positions do not
shift as the number of visible tanks changes between selections.

**Paginate past the screen.** Where a group has far more elements than fit, a next/previous pattern over the
slots - buttons plus a procedure shifting the offset used in the ``Nth`` calls - handles it without adding
slots.

For 600 tanks spread across 200 plants, this comes to a handful of widget slots. The number to build is set by
the plant with the most tanks.

.. spelling:word-list::

   scrollbar
