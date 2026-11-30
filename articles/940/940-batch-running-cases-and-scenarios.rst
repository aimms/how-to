Batch-Run a Set of Cases or Scenarios
=====================================

.. meta::
   :description: The standalone data manager batch tool was removed in AIMMS 4.86 and there is no one-click solve-all-scenarios without PRO; both are a short loop over CaseFileLoad, apply and CaseFileSave, which is also more flexible than the tool was.
   :keywords: CaseFileLoad, CaseFileSave, CaseFileURL, CurrentCaseSelection, apply, StringToElement, LoadCase, SaveCase, batch run, scenario sweep, case comparison

Two requests that turn out to be the same loop: running a procedure over a selection of case files, and solving a
set of scenarios one after another in a single run.

Neither has a built-in button any more. The standalone data manager batch tool was removed in AIMMS 4.86, and
without AIMMS PRO there is no native solve-all-scenarios feature. Both are a short procedure, and the procedure is
more capable than the tool was.

.. seealso::

   * `Managing multiple case selections <https://documentation.aimms.com/user-guide/data-management/case-management/managing-multiple-case-selections.html>`__
   * :doc:`../150/150-solve-in-loop`

Applying a Procedure to a Case Selection
-----------------------------------------

The WinUI still offers a multiple-case-file selection, which lands in ``CurrentCaseSelection``. Iterating it is
straightforward once you know that :any:`CaseFileURL` turns a selection element into a loadable path, and that
``apply`` calls a procedure held in an element parameter:

.. code-block:: aimms

    Procedure MainExecution {
        Body : {
            ep_proc := StringToElement( AllProcedures, "pr_computeTotalPrice", 0 );

            for IndexCurrentCaseSelection do
                sp_fn := CaseFileURL( IndexCurrentCaseSelection );

                CaseFileLoad( sp_fn );
                apply( ep_proc );
                CaseFileSave( sp_fn, AllIdentifiers );
            endfor;
        }
        StringParameter sp_fn;
        ElementParameter ep_proc {
            Range   : AllProcedures;
            Default : 'MainExecution';
        }
    }

As written this overwrites each input case. Writing to a separate output folder instead is a one-line change to the
``CaseFileSave`` path - and it is something the removed tool could not do at all.

Sweeping Scenarios
-------------------

The scenario version differs only in what varies per iteration and where the result goes:

#. Build a set of the scenarios to run.
#. Per scenario: make sure the output folder exists, load that scenario's case with :any:`CaseFileLoad` - or, for a
   parameter sweep, simply assign the parameter instead of loading anything - solve, then :any:`CaseFileSave` into
   the output folder under a name unique to the scenario.
#. Afterwards, load the saved cases together and use case comparison to look at them side by side.

The parameter-sweep variant is worth noting separately: when the scenarios differ by one value rather than by a
whole dataset, there is no case file to load, and the loop is just assign-solve-save.

.. note::
   Older material on this describes ``LoadCase`` and ``SaveCase``. The current functions are
   :any:`CaseFileLoad` and :any:`CaseFileSave`, which is what the code above uses.

Why the Loop Is Better Than the Tool
-------------------------------------

Beyond the output folder, writing it out means the batch can do things the built-in version could not: skip
scenarios by a condition, stop on a solver status, write a summary row per scenario as it goes, or vary the
procedure applied per case.

For a batch large enough that solve time matters, see :doc:`../929/929-tuning-many-small-solves` - solving the
scenarios asynchronously rather than in sequence is the same loop with a different execution call.
