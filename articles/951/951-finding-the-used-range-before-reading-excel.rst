Find How Much Data an Excel Sheet Holds Before Reading It
=========================================================

.. meta::
   :description: AXLL needs its ranges up front, but the number of populated rows is often unknown; four functions report the used range directly, and an error-handling workaround covers the versions and cases they do not.
   :keywords: AXLL, FirstUsedRowNumber, LastUsedRowNumber, FirstUsedColumnNumber, LastUsedColumnNumber, used range, ReadSet, ReadList, ModeForUnknownElements, empty header cell

Reading a range with AXLL means naming the range first, and the number of populated rows is frequently not known
until the file is open. Giving the range Excel's row limit works, and produces warnings about ignored empty rows
along with a good deal of wasted reading.

.. seealso::

   * :doc:`../85/85-using-axll-library`
   * :doc:`../901/901-reading-excel-data-sheets-axll-vs-dex`

Ask the Sheet
--------------

Four functions report the used range, so the ranges can be built from what is actually there:

* :any:`axll::FirstUsedRowNumber` and :any:`axll::LastUsedRowNumber`
* :any:`axll::FirstUsedColumnNumber` and :any:`axll::LastUsedColumnNumber`

.. code-block:: aimms

    axll::OpenWorkBook( sp_workbook );
    axll::SelectSheet( "Data" );

    p_firstRow := axll::FirstUsedRowNumber();
    p_lastRow  := axll::LastUsedRowNumber();

    axll::ReadList(
        IdentifierReference    :  p_demand,
        RowHeaderRange         :  FormatString( "A%i:A%i", p_firstRow + 1, p_lastRow ),
        DataRange              :  FormatString( "C%i:C%i", p_firstRow + 1, p_lastRow ),
        ModeForUnknownElements :  1 );

The ``+ 1`` on the first row is the usual case of skipping a header row; where the sheet has none, drop it.

When the Functions Are Not Enough
----------------------------------

They report the used range of the *sheet*, which is not always the boundary you need - a sparse
higher-dimensional list can have populated cells well past the point where the column you are reading stops.

For those cases, read with an oversized range and let AXLL tell you where the data ended.

For a one-dimensional identifier, :any:`axll::ReadSet` handles it directly: give it a large range and it stops at
the first empty cell, and the resulting set's cardinality is the count.

For a general list, set ``ModeForUnknownElements`` to 1 so the read raises a warning naming the first empty header
cell, and catch it:

.. code-block:: aimms

    block
        empty sp_warning;

        axll::ReadList(
            IdentifierReference    :  sp_temp,
            RowHeaderRange         :  "A2:A10000",
            DataRange              :  "C2:C10000",
            ModeForUnknownElements :  1,
            MergeWithExistingData  :  0 );

    onerror err do
        sp_warning := SubString( errh::Message(err),
                                 FindString( errh::Message(err), " A" ),
                                 FindString( errh::Message(err), " in" ) );
        errh::MarkAsHandled(err);
    endblock;

The message reads::

    ReadList : Cell A9351 in Requirement: Remaining rows are ignored after empty header cell.

so searching from ``" A"`` to ``" in"`` extracts ``A9351``.

.. warning::
   This parses a message string, so it breaks if the wording changes, and it is unreliable for
   higher-dimensional lists where the first empty header cell is not the end of the data. Use the used-range
   functions wherever they answer the question, and treat this as the fallback it is.
