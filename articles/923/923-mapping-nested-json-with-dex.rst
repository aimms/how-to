Map Nested JSON With DEX
========================

.. meta::
   :description: Mapping realistic JSON to AIMMS identifiers - nested objects, unnamed array indices, and two arrays that have to be joined on a shared field - with iterative-binds-to, iterative-reset and force-dense.
   :keywords: DEX, JSON mapping, ObjectMapping, ArrayMapping, ValueMapping, iterative-binds-to, iterative-reset, force-dense, binds-to, nested JSON, join on shared key

The Data Exchange library's own example is a fine starting point, but it does not make clear how to handle JSON as
it actually arrives: objects inside objects, arrays whose indices are nowhere named in the file, and two arrays
that only relate to each other through a shared field.

.. seealso::

   * `Mapping attributes <https://documentation.aimms.com/dataexchange/mapping.html>`__
   * :doc:`../534/534-dealing-with-the-different-data-types`: the mapping basics for each supported format.

The Three Mapping Elements
---------------------------

``ObjectMapping`` corresponds to a JSON object, ``ArrayMapping`` to an array, and ``ValueMapping`` to a scalar
leaf. Beyond those, four attributes carry most of the work:

``maps-to``
    Binds a JSON field to a named AIMMS identifier, optionally indexed.

``binds-to``
    Binds a field's *value* to an index, so the value becomes a set element rather than data.

``iterative-binds-to``
    Used inside an ``ArrayMapping``, binds each array element to a **new element** of a set. This is what gives
    an index to an array whose positions the JSON never names.

``iterative-reset="1"``
    Resets that element numbering each time the mapping runs. Without it, re-reading the same file appends fresh
    elements to the set instead of reusing the existing ones.

Nested Objects and Unnamed Array Indices
-----------------------------------------

Take a ``DeviceData`` object holding three scalars, a two-dimensional table, and an array of objects each with a
scalar and a nested one-dimensional array. The declarations need a set per array dimension:

.. code-block:: aimms

    Parameter p_minimumMired;
    Parameter p_maximumMired;

    Set s_fluxRow      { Index: fc1; }
    Set s_fluxCol      { Index: fc2; }
    Parameter p_fluxConnectivity       { IndexDomain: (fc1,fc2); }
    Parameter p_fluxConnectivityDomain { IndexDomain: (fc1,fc2); Definition: 1; }

    Set s_led          { Index: lp1; }
    Set s_ledResistor  { Index: lp2; }
    Parameter p_ledVf  { IndexDomain: lp1; }
    Parameter p_ledR   { IndexDomain: (lp1,lp2); }

and the mapping nests to match the file:

.. code-block:: xml

    <AimmsJSONMapping>
      <ObjectMapping>
        <ObjectMapping name="DeviceData">
          <ValueMapping name="minimumMired" maps-to="p_minimumMired"/>
          <ValueMapping name="maximumMired" maps-to="p_maximumMired"/>
        </ObjectMapping>

        <ArrayMapping name="FluxConnectivityTable" iterative-reset="1">
          <ArrayMapping iterative-binds-to="fc1" iterative-reset="1">
            <ValueMapping iterative-binds-to="fc2"
                          maps-to="p_fluxConnectivity(fc1,fc2)"
                          force-dense="p_fluxConnectivityDomain(fc1,fc2)"/>
          </ArrayMapping>
        </ArrayMapping>

        <ArrayMapping name="LedParams" iterative-reset="1">
          <ObjectMapping iterative-binds-to="lp1">
            <ValueMapping name="Vf" maps-to="p_ledVf(lp1)"/>
            <ArrayMapping name="R" iterative-reset="1">
              <ValueMapping iterative-binds-to="lp2" maps-to="p_ledR(lp1,lp2)"/>
            </ArrayMapping>
          </ObjectMapping>
        </ArrayMapping>
      </ObjectMapping>
    </AimmsJSONMapping>

Two ``ArrayMapping`` levels nested with ``iterative-binds-to`` on each is what turns a JSON matrix into a
two-dimensional parameter. The same shape one level down handles the array inside each ``LedParams`` object.

``force-dense`` appears here on the table only, and it concerns *writing*: it makes a value appear in the output
even when the identifier holds its default. On a read it does nothing. Use it only where the JSON has to contain
those values.

Joining Two Arrays on a Shared Field
-------------------------------------

The other common shape is two arrays that relate through a field rather than through nesting:

.. code-block:: json

    {
      "CaseTable": [
        { "Case": 1, "Specification": "Specification 1" },
        { "Case": 2, "Specification": "Specification 2" }
      ],
      "PriceTable": [
        { "Contract": "X", "Specification": "Specification 1", "Price": 100 },
        { "Contract": "X", "Specification": "Specification 2", "Price": 200 }
      ]
    }

The wanted result is ``p_price(i_case, i_contract)``, with ``p_price(2,'X') = 200`` - but the two arrays share
only the ``Specification`` string, not the numeric case id.

Bind that shared field to the **same index** in both arrays, and DEX joins them on it:

.. code-block:: xml

    <AimmsJSONMapping>
      <ObjectMapping>
        <ArrayMapping name="CaseTable">
          <ObjectMapping>
            <ValueMapping name="Specification" binds-to="i_case"/>
            <ValueMapping name="Case"          maps-to="p_caseNumber(i_case)"/>
          </ObjectMapping>
        </ArrayMapping>

        <ArrayMapping name="PriceTable">
          <ObjectMapping>
            <ValueMapping name="Specification" binds-to="i_case"/>
            <ValueMapping name="Contract"      binds-to="i_contract"/>
            <ValueMapping name="Price"         maps-to="p_price(i_case,i_contract)"/>
          </ObjectMapping>
        </ArrayMapping>
      </ObjectMapping>
    </AimmsJSONMapping>

The cases are then identified by their specification label, with the numeric id read alongside as ordinary data.
Identifying them by number instead would mean resolving the number for each specification before the price rows
could be placed - work the shared binding avoids entirely.
