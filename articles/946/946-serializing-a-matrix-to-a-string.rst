Serialize a Two-Dimensional Parameter to One String
===================================================

.. meta::
   :description: A reusable function turning a matrix-shaped parameter into a single delimited string, made generic over any pair of index sets by declaring its argument over local sets passed by reference.
   :keywords: FormatString, string parameter, two-dimensional parameter, delimiter, generic function, local sets, pass by reference, serialization

Turning a table-shaped parameter into one delimited string - values within a row separated by ``,`` and rows by
``|`` - is a small job that is worth writing once as a function rather than inline each time.

From a parameter over ``(i_place, i_col)``:

.. csv-table::
   :header: "Location", "Lat", "Long"
   :widths: 34, 33, 33

   "Place1", "1", "2"
   "Place2", "3", "4"
   "Place3", "5", "5"

the wanted result is::

    1, 2 | 3, 4 | 5, 5

Calling It
-----------

.. code-block:: aimms

    sp_line := fnc_strFromMat( p_data(i_place, i_col) );

What Makes It Reusable
-----------------------

The argument is declared over two **local sets**, passed by reference, rather than over the actual index sets of any
particular parameter:

.. code-block:: aimms

    Function fnc_strFromMat {
        Arguments : (p_mat);
        Range     : string;

        Set s_rows { Index: i_r; Property: Input; }
        Set s_cols { Index: i_c; Property: Input; }

        Parameter p_mat {
            IndexDomain : (i_r, i_c);
            Property    : Input;
        }
    }

That is the part that decides whether this is a utility or a one-off. Declared over ``i_place`` and ``i_col``
directly, the function works for one parameter; declared over local sets, it works for any two-dimensional
parameter, and the caller's own index sets bind to them at the call.

The Body
---------

Accumulate into a string parameter while walking the matrix, choosing the separator by position: ``", "`` when
another column follows in the same row, ``" | "`` when the next element begins a new row, and nothing after the last.

Deciding the separator from *position* rather than appending one after every element is what avoids a trailing
delimiter - the usual defect in this kind of routine, and one that only shows up when whatever consumes the string
is strict about it.

.. note::
   A complete implementation is attached to the source community thread as ``ctd.zip``.

A Caveat on Size
-----------------

String concatenation in a loop is fine at report scale and not at data scale. For a large matrix, or output measured
in megabytes, write to a file or a memory stream instead of building one string - see
:doc:`../328/328-writing-reading-text-files`.
