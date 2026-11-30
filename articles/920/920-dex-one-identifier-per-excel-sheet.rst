Export One Identifier per Excel Sheet With DEX
==============================================

.. meta::
   :description: Exporting many identifiers to Excel with one per sheet does not need a loop of AXLL calls; annotating the identifiers and generating the mapping from those annotations does it in two statements.
   :keywords: DEX, Excel export, dex::Dataset, dex::TableName, dex::ColumnName, GenerateDatasetMappings, WriteToFile, AutoTablePrefix, AXLL, mapping file

Exporting a collection of variables and parameters to Excel, one identifier per tab and clean enough to be read
back in, is a job people usually start doing the hard way.

``write AllVariables to file`` produces output nobody wants to read - basic/non-basic noise, awkward orientation
for anything multi-dimensional. Doing it properly with AXLL means an :any:`axll::CreateSheet` and an
:any:`axll::WriteTable` per identifier, which works and does not scale. Trying to drive those from a loop over a
set of identifier names runs into the fact that a set element cannot be passed as an external function argument.

The Data Exchange library does the whole thing from annotations.

.. seealso::

   * `Generating the dataset mapping files from annotations <https://documentation.aimms.com/dataexchange/standard.html#generating-the-dataset-mapping-files-from-annotations>`__
   * :doc:`../901/901-reading-excel-data-sheets-axll-vs-dex`: choosing between AXLL and DEX in the first place.

Annotate, Generate, Write
--------------------------

**Annotate the identifiers** with ``dex::Dataset`` and ``dex::TableName``, and optionally ``dex::ColumnName`` on
the indices.

The annotations can go on a **section** rather than on each identifier, and everything underneath inherits them.
That is the part that makes this scale: a declaration section containing identifiers that share indices becomes
a table, with one annotation.

**Generate the mapping** from those annotations:

.. code-block:: aimms

    dex::GenerateDatasetMappings;

typically from ``MainExecution``. This writes an XML mapping into ``Mappings/Generated/`` -
``StuffToExport-Excel.xml``, for a dataset named ``StuffToExport``. There is no mapping file to hand-author and
no Excel-based mapping to supply.

**Write the workbook:**

.. code-block:: aimms

    dex::WriteToFile( "MyTabbedWorkbook.xlsx", "Generated/StuffToExport-Excel" );

One sheet per grouping, laid out as the annotations describe.

Controlling the Grouping
-------------------------

To put several identifiers that share indices on **one** sheet as columns, set ``Table``, ``TableName`` and
``ColumnName`` on the individual identifiers rather than relying on section-level inheritance alone.

``dex::AutoTablePrefix`` is the shortcut when the tab names do not matter: it puts every identifier sharing the
same indices onto one tab, naming it automatically. It cannot split that further into one tab per identifier -
that needs an explicit ``TableName`` each.

When Mapping Errors Appear After a Change
------------------------------------------

Two errors show up while iterating on annotations, and neither says what is actually wrong.

.. code-block:: none

    AddMapping ...: Array node 'rows' should have a single child node or an included mapping
    AddMapping ...: JSON root node should have a single child

In practice these come from stale generated files. Delete the ``Mappings/`` and ``Schema/`` folders, restart
AIMMS, and let ``dex::GenerateDatasetMappings`` rebuild them.

.. code-block:: none

    AddMapping ...: Unable to parse mapping file ... at location N: No document element found

This one appears after removing ``TableName`` and trying to use ``ColumnName`` on its own. Specify ``Table``,
``TableName`` and ``ColumnName`` together.
