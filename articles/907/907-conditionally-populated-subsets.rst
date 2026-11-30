Build Subsets That Are Sometimes Empty
======================================

.. meta::
   :description: Two ways to declare subsets that should come out empty under some data conditions - a procedural SetElementAdd loop, and a conditional if-else inside the set's own Definition attribute using ElementRange.
   :keywords: subset, empty set, SetElementAdd, Definition attribute, ElementRange, conditional set, dummy elements, balanced transportation problem

Splitting one set into several subsets by position or count is routine, until one of those subsets has to
come out empty for some data. A balanced transportation model is the typical case: volunteers are matched to
people in need, supply and demand have to balance, and whichever side is short gets padded with dummy
elements. The subset of dummy elements on a side should be empty exactly when that side was not short.

Computing the subset's boundary arithmetically is the natural first attempt, and it is where this goes wrong.
An element range built as ``{ N - dummyCount + 1 .. N }`` degenerates when ``dummyCount`` is 0 into something
like ``{ 13 .. 12 }``, which is not the empty set you wanted.

There are two clean ways to do it.

.. seealso::

   * :doc:`../190/190-empty-sets`: why a set carrying a ``Definition`` cannot be reset procedurally - which
     decides between the two approaches below.

Approach 1: An Undefined Subset, Populated Procedurally
--------------------------------------------------------

Declare the subsets with **no** ``Definition`` attribute - plain subsets of the master set, no initial data -
and fill them in a procedure with :any:`SetElementAdd`, branching on position:

.. code-block:: aimms

    for i_n do
        if ord(i_n) <= p_nrInNeed then
            SetElementAdd( s_inNeed, ep_helper, i_n );

        elseif ( ord(i_n) >  p_nrInNeed ) and
               ( ord(i_n) <= p_nrInNeed + p_nrInNeedDummies ) then
            SetElementAdd( s_inNeedDummies, ep_helper, i_n );

        elseif ( ord(i_n) >  p_nrInNeed + p_nrInNeedDummies ) and
               ( ord(i_n) <= p_nrInNeed + p_nrInNeedDummies + p_nrVolunteers ) then
            SetElementAdd( s_volunteers, ep_helper, i_n );

        else
            SetElementAdd( s_volunteerDummies, ep_helper, i_n );
        endif;
    endfor;

``ep_helper`` is the element parameter that :any:`SetElementAdd` requires as its second argument; declare it
over the master set. It receives each newly added element as a side effect and is not otherwise used here.

Because these subsets carry no definition they start out empty and hold only what the loop adds. A subset the
loop never adds to - because ``p_nrInNeedDummies`` is 0, say - simply stays empty. No special case needed.

Run the procedure whenever the underlying counts may have changed, for instance from
``MainInitialization`` or right after loading data.

Approach 2: A Conditional Expression in the Set's Definition
------------------------------------------------------------

A set's ``Definition`` attribute can itself hold a conditional expression, and that expression is allowed to
evaluate to the empty set. This is the less obvious of the two:

.. code-block:: aimms

    Set s_dummyInNeed {
        SubsetOf   : s_allPeople;
        Index      : i_nd;
        Definition : {
            if p_nrVolunteers > p_nrInNeed then
                ElementRange( 1, p_nrVolunteers - p_nrInNeed, prefix: "n_d-" )
            else
                {}
            endif
        }
    }

This states the requirement directly: given a surplus of volunteers, generate that many dummy elements;
otherwise, nothing. Being a genuine definition, the set recomputes itself whenever ``p_nrVolunteers`` or
``p_nrInNeed`` change - no procedure, no loop, no re-run to remember.

.. note::

   A working project building four such conditionally generated subsets - used among other things as node
   sets in a network diagram - is attached to the
   `source community thread <https://community.aimms.com/research-aimms-questions-39/how-to-define-a-set-as-empty-under-a-certain-condition-713>`__
   as ``PeopleAssignment.zip``.

Which to Choose
----------------

Approach 1 gives full control and extends to arbitrary branching logic, at the cost of having to re-run the
population procedure whenever the data changes.

Approach 2 is declarative and never goes stale. The trade-off is that a defined set **cannot** be emptied or
assigned procedurally afterwards - if the set has to become editable by code or by the user later, its
``Definition`` has to be removed first.

.. spelling:word-list::

   repopulated
