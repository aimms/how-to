Parse a Delimited Excel Cell Into an Ordered Set
================================================

.. meta::
   :description: An order-sensitive sequence packed into one delimited Excel cell can be turned into an ordered AIMMS set automatically, with StringOccurrences, FindNthString, SubString and StringToElement, rather than hand-maintaining a data block.
   :keywords: StringOccurrences, FindNthString, SubString, StringToElement, ordered set, delimited string, AXLL, parsing, sequence

A column in Excel holds a sequence per row, packed into one cell as ``a,b,c``, and the order matters. Reproducing
it as an ordered AIMMS set by hand-pasting a ``data { }`` block works once and then goes stale the next time the
sheet changes.

The parse is five string functions and an append.

.. seealso::

   * :doc:`../85/85-using-axll-library`
   * :doc:`../946/946-serializing-a-matrix-to-a-string`: the same problem in the other direction.

The Chain
----------

#. Read the column into a string parameter, one string per row, with AXLL.

#. Count the delimiters in the row with :any:`StringOccurrences` - that gives the number of values, one more than
   the number of separators.

#. Locate each delimiter with :any:`FindNthString`, which takes the occurrence number.

#. Cut each value out between consecutive delimiter positions with :any:`SubString`.

#. Turn each piece into a set element with :any:`StringToElement`, and append it with ``+=``.

.. code-block:: aimms

    p_nValues := StringOccurrences( sp_row, "," ) + 1;

    for i_n | i_n <= p_nValues do
        p_from := if i_n = 1 then 1
                  else FindNthString( sp_row, ",", i_n - 1 ) + 1 endif;

        p_to   := if i_n = p_nValues then StringLength( sp_row )
                  else FindNthString( sp_row, ",", i_n ) - 1 endif;

        s_sequence += StringToElement( s_allValues, SubString( sp_row, p_from, p_to ), 1 );
    endfor;

Why the Order Survives
-----------------------

Appending with ``+=`` in left-to-right order is what carries the sequence across. The set has to be able to hold
that order - see
`the OrderBy attribute <https://documentation.aimms.com/language-reference/non-procedural-language-components/set-declaration/set-declaration-and-attributes.html#the-orderby-attribute>`__
for ``OrderBy: user``, without which the elements land in element-number order and the whole exercise is lost.

The boundary conditions in the loop are where this goes wrong in practice. The first value starts at position 1
rather than after a delimiter, and the last ends at the string's length rather than before one - which is why both
bounds are conditional above.

The Payoff
-----------

Being a parse rather than a transcription, it re-runs. When someone edits the spreadsheet, the set follows, and
nobody has to notice that the ``data { }`` block no longer matches.
