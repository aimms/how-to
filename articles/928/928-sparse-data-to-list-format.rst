Present Sparse Data as a Compacted List
=======================================

.. meta::
   :description: Showing each row's populated values compacted left to right, rather than in their original sparse column positions, is a job for an indexed set whose index is bound to that row's populated columns.
   :keywords: indexed set, sparse data, list format, compacted presentation, membership filter, ord, string parameter, presentation layer

Sparse tabular data - a table where each row has a different number of populated columns - often needs to be shown
as a list per row instead: each row's values pushed left with no gaps, rather than sitting in their original
columns. The data does not change; only how it is presented.

The structural idea that makes this straightforward is an **indexed set**.

.. seealso::

   * :doc:`../926/926-element-parameters-as-indices-of-sparse-data`

The Indexed Set
----------------

Declare a set of list *positions*, running from 1 to at most the number of columns in the original table, and an
indexed set holding - per row - the columns that are actually populated:

.. code-block:: aimms

    Set s_positions {
        SubsetOf : Integers;
        Index    : i_pos;
        Definition : { 1 .. card(s_columns) };
    }

    Set is_colElems {
        IndexDomain : i_row;
        SubsetOf    : s_columns;
        Index       : i_populatedCol;
        Definition  : { i_col | p_data(i_row, i_col) };
    }

``is_colElems(i_row)`` is the piece doing the work: for each row it is exactly that row's populated columns, in
order.

Filling the List
-----------------

The explicit way needs two references to the indexed set - one to limit which columns are visited, and a second to
find a given column's *position* within that row's set, which is where it lands in the compacted list.

The compact way avoids the second reference by binding the column index directly to the row's own set rather than
to the full column set with a membership test:

.. code-block:: aimms

    p_list(i_row, i_pos) := sum( i_populatedCol in is_colElems(i_row)
                                 | ord(i_populatedCol, is_colElems(i_row)) = i_pos,
                                 p_data(i_row, i_populatedCol) );

Because the index now ranges only over the populated columns, there is no combination to test and discard. The
:any:`Ord` call takes the indexed set as its second argument, which is what gives the position *within that row*
rather than within the full column set - the detail that makes the compaction correct when different rows have
different columns populated.

Rendering It
-------------

Once the positions are established, copying the values across is a plain assignment. Where the row has to appear as
an actual line of text - in a report, or a single interface cell - build a string parameter over the rows from the
list, which is then one identifier to display rather than a variable number of them.
