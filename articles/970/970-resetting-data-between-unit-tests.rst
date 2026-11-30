Reset Data Between Unit Tests
=============================

.. meta::
   :description: A blanket empty between tests wipes InitialData that is never re-applied and destroys internal state belonging to CDM, DEX and runtime libraries; cloned data sets in the AIMMSUnitTest library are built for this.
   :keywords: AIMMSUnitTest, cloned data sets, unit test, empty, InitialData, CDM, DEX, runtime library, CaseFileLoad, test isolation

Tests have to start from a known state, or their outcome depends on the order they ran in. A blanket ``empty`` over
all identifiers is the obvious way to get there and does two kinds of damage.

.. seealso::

   * `Creating cloned data sets <https://documentation.aimms.com/unit-test/creating.html#creating-cloned-data-sets>`__
   * :doc:`../716/716-initialdata-silently-empty`

Why a Blanket empty Is Not It
------------------------------

It clears parameters carrying ``InitialData``, and that attribute is applied once at model initialization and never
again. So the second test onwards runs against parameters that are empty rather than at their initial values, and
nothing reports it.

More seriously, it destroys internal state belonging to generic libraries - CDM, DEX, or runtime libraries built on
them. Those failures surface later in the run, in a different test, which makes them expensive to trace back.

Cloned Data Sets
-----------------

The AIMMSUnitTest library supports **cloned data sets** for exactly this. Given a set of identifiers - everything in
one section of the model, typically - it creates a clone of their current values inside a runtime library it manages.

From that clone you can restore the original data, or compare the current values against it to check what a test
actually changed. The second use is worth as much as the first: it turns "did this test have the effect it claimed"
into an assertion rather than an inspection.

The `DataExchange library's own unit test project <https://documentation.aimms.com/_downloads/4a2049a16b82027d4ee077b14e043d4d/DataExchangeTest.zip>`__
uses this throughout and is a good worked reference.

A Simpler Alternative
----------------------

A dedicated case file holding the test data, reloaded with :any:`CaseFileLoad` after each test, also works.

The cost is maintenance: the case file has to be updated whenever a test or an identifier is added, and forgetting to
is a failure that looks like a broken test rather than stale fixture data.

If You Do Use empty
--------------------

Scope it to identifiers you own, meaning your own model's main section, and leave anything belonging to CDM, DEX or
another library alone. :doc:`../190/190-empty-sets` covers building that scope as a subset rather than a list, along
with the way ``empty`` behaves differently depending on the kind of set you point it at.
