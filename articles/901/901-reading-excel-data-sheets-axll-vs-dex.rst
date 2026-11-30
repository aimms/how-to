Reading Excel Data Sheets: AXLL vs. DEX
=======================================

.. meta::
   :description: Compares three ways of reading Excel data sheets into AIMMS - the AXLL library, DEX with a manual XML mapping, and DEX with annotations - using the same example for all three.
   :keywords: AXLL, Excel, data sheet, Data Exchange Library, DEX, XML mapping, annotations, dex::ReadFromFile, axll::LastUsedRowNumber, ColumnMapping

When Excel is the data source, there are three ways to read data sheets into AIMMS: the AXLL library,
the Data Exchange Library (DEX) with a manually created XML mapping file, or DEX using annotations
that generate the mapping from the model structure itself. Each of these is documented on its own,
but the trade-offs between them only become clear when the same example is worked out in all three
ways, which is what this article does.

By a *data sheet* we mean a sheet holding a single table: a header row, followed by one data record
per row. If a single sheet contains several tables, or a mix of tables and scalars, use AXLL - DEX
expects one table per sheet.

.. seealso::

   * :doc:`../122/122-AXLL-Library`: reading and writing Excel with the AXLL library.
   * :doc:`../534/534-dealing-with-the-different-data-types`: writing mapping files for the formats DEX supports.

The Running Example
--------------------

Two sheets, each with a header row followed by one data record per row:

* ``Sheet1`` has columns ``a``, ``b``, ``d1``, ``d2`` and maps to ``p_d1(i_a,i_b)`` and ``p_d2(i_a,i_b)``.
* ``Sheet2`` has columns ``a``, ``b``, ``c``, ``e1``, ``e2``, ``e3`` and maps to ``p_e1(i_a,i_b,i_c)``,
  ``p_e2(i_a,i_b,i_c)`` and ``p_e3(i_a,i_b,i_c)``.

So two sheets and five parameters, where the leading columns of each sheet hold the index values and
the remaining columns hold the data.

Using the AXLL Library
-----------------------

With AXLL you read by *position*: you construct an Excel range string for each block of cells you
want, and read it into an identifier. Because all indices of the parameters sit in columns, this is a
list format, so :any:`axll::ReadList` is the function to use. To avoid reading past the last row of
data, :any:`axll::LastUsedRowNumber` is used to build the range strings:

.. code-block:: aimms

    axll::OpenWorkBook(WorkBookName);
    axll::SelectSheet("Sheet1");

    LastRow := axll::LastUsedRowNumber();

    axll::ReadList(
        IdentifierReference    :  p_d1,
        RowHeaderRange         :  FormatString("A2:B%i", LastRow),
        DataRange              :  FormatString("C2:C%i", LastRow),
        ModeForUnknownElements :  1);

    axll::ReadList(
        IdentifierReference    :  p_d2,
        RowHeaderRange         :  FormatString("A2:B%i", LastRow),
        DataRange              :  FormatString("D2:D%i", LastRow),
        ModeForUnknownElements :  1);

Two things follow from this. First, the index columns are part of every call, so with two parameters
sharing the same index columns the same index data is read twice. Second, and more importantly,
because the read is by position, swapping two columns in the source file does not produce an error:
the read succeeds and the data ends up in the wrong parameters.

Using DEX With a Manually Created Mapping File
-----------------------------------------------

DEX relates columns to AIMMS identifiers through an XML mapping file, in which each column is matched
by the name in the header row:

.. code-block:: xml

    <AimmsExcelMapping>
      <TableMapping name="Sheet1">
        <RowMapping name="row1">
          <ColumnMapping name="a"  binds-to="i_a"/>
          <ColumnMapping name="b"  binds-to="i_b"/>
          <ColumnMapping name="d1" maps-to="p_d1(i_a,i_b)"/>
          <ColumnMapping name="d2" maps-to="p_d2(i_a,i_b)"/>
        </RowMapping>
      </TableMapping>
      <TableMapping name="Sheet2">
        <RowMapping name="row2">
          <ColumnMapping name="a"  binds-to="i_a"/>
          <ColumnMapping name="b"  binds-to="i_b"/>
          <ColumnMapping name="c"  binds-to="i_c"/>
          <ColumnMapping name="e1" maps-to="p_e1(i_a,i_b,i_c)"/>
          <ColumnMapping name="e2" maps-to="p_e2(i_a,i_b,i_c)"/>
          <ColumnMapping name="e3" maps-to="p_e3(i_a,i_b,i_c)"/>
        </RowMapping>
      </TableMapping>
    </AimmsExcelMapping>

Reading both sheets is then a single call:

.. code-block:: aimms

    dex::AddMapping(
        mappingName :  "ExcelSheets",
        mappingFile :  "Mappings/ExcelSheets.xml");

    dex::ReadFromFile(
        dataFile    :  WorkBookName,
        mappingName :  "ExcelSheets");

Compared to AXLL: there are no range strings to construct and no last used row to track, and because
columns are matched by their header name, reordering the columns in the source file does not cause a
silent misread.

Using DEX With Annotations
---------------------------

The mapping above does not have to be written by hand. The same structure can be expressed as
annotations on the model tree, at three levels:

* ``dex::Dataset`` on the section holding the identifiers, to associate them with a dataset.
* ``dex::TableName`` on the section per table, inherited by everything nested under it - this is what
  becomes the sheet name.
* ``dex::ColumnName`` per identifier and per index, for the column headers. If it is omitted, the
  identifier name is used as the column name.

Once the identifiers are annotated, the mapping files are generated from the model with
:any:`dex::GenerateDatasetMappings`, and reading becomes a call against a generated mapping instead of
a hand-maintained XML file. The advantage over the manual mapping is that the mapping cannot drift out
of sync with the model as identifiers are renamed or added; the cost is that the layout of the file is
now dictated by the model structure rather than chosen freely.

.. seealso::

   * `Generating the dataset mapping files from annotations <https://documentation.aimms.com/dataexchange/standard.html#generating-the-dataset-mapping-files-from-annotations>`__:
     the full annotation reference.

Which One to Use
-----------------

.. csv-table::
   :header: "Situation", "Use"
   :widths: 60, 40

   "A single sheet holding multiple tables and/or scalars, without a consistent per-row structure", "AXLL"
   "One table per sheet; you want an explicit mapping artifact and resilience against column reordering", "DEX with a manual XML mapping"
   "One table per sheet; you want the mapping to follow the model automatically", "DEX with annotations"

Put more generally: DEX is the row-based option, and it is the simpler one whenever the layout is - or can be
made - a plain table per sheet. AXLL is the cell-level option, and it is the one to reach for when the
integration needs control over placement and formatting rather than just moving tabular data.

.. seealso::

   * :doc:`../920/920-dex-one-identifier-per-excel-sheet`: exporting many identifiers, one per sheet, from annotations.

.. spelling:word-list::

   AXLL
   axll
   dex
   misread
