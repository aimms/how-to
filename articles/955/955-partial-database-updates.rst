Update Part of a Database Table Without Clearing the Rest
=========================================================

.. meta::
   :description: Dense mode replaces the whole table and insert mode only adds; there is no mode that replaces some rows and leaves the others, but an indexed DatabaseTable declaration turns each index value into its own replaceable slice.
   :keywords: DatabaseTable, IndexDomain, dense mode, insert mode, replace mode, partial update, Mapping, write to table, database

Writing to a database table offers dense mode, which clears the rows it does not write, and insert mode, which adds
without clearing. Neither expresses "replace this month's rows and leave every other month alone", and the
combination of the two is not supported.

The way to get it is to make the scope of the update part of the table declaration.

.. seealso::

   * `Communicating with databases <https://documentation.aimms.com/language-reference/data-communication-components/communicating-with-databases/index.html>`__

An Indexed DatabaseTable
-------------------------

Declaring the ``DatabaseTable`` with an ``IndexDomain`` over the dimension that scopes the update makes each index
value address its own slice of the underlying table:

.. code-block:: aimms

    DatabaseTable db_tableSelectedDay {
        IndexDomain : i_day;
        DataSource  : sp_datasource;
        TableName   : "TableAB";
        Mapping     : {
            "pr"    --> i_product,
            "reg"   --> i_region,
            "date"  --> i_day,
            "price" --> p_price(i_product, i_region, i_day),
            "sold"  --> p_sold(i_product, i_region, i_day)
        }
    }

The index appears twice, and both are necessary: in the ``IndexDomain``, which is what makes the declaration a
slice rather than the whole table, and in the ``Mapping`` against the table's own date column, which is what ties a
slice to the rows that belong to it.

Writing a Subset
-----------------

Loop over the subset you want to replace and write each slice in dense replace mode:

.. code-block:: aimms

    Procedure pr_writeSelectedMonth {
        Body : {
            for i_sday do
                write p_price(i_product, i_region, i_sday),
                      p_sold(i_product, i_region, i_sday)
                to table db_tableSelectedDay(i_sday) in dense replace mode;
            endfor;
        }
    }

Each iteration replaces one day completely - including deleting rows for that day that the model no longer holds,
which is what dense mode was wanted for - and touches nothing outside it.

The Trade-off
--------------

This is one database round trip per slice rather than one for the table. On a month of days that is fine; on a
fine-grained index over a long horizon it is not, and the scoping index should be chosen accordingly.

Choose the coarsest index that still isolates what changes. Scoping by month rather than by day, where the update
really is monthly, is the same technique at a thirtieth of the cost.
