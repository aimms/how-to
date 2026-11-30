A New Solver Version Does Not Appear After an Upgrade
=====================================================

.. meta::
   :description: A solvers.slv file in the project root pins the project to the solver versions that existed when it was written, so an upgraded AIMMS shows none of the newer ones in AllSolvers; selecting the solver dynamically avoids the problem recurring.
   :keywords: solvers.slv, AllSolvers, CurrentSolver, solver configuration, CPLEX, ODH-CPLEX, AIMMS Cloud, StringToElement, FindString, upgrade

After upgrading AIMMS, a project last configured two years ago against CPLEX 12.9 still offers only CPLEX 12.9.
The newer versions bundled with the current release are not in :any:`AllSolvers`, so there is nothing to point the
project at.

.. seealso::

   * :doc:`../178/178-change-default-solver`
   * `Solvers availability <https://documentation.aimms.com/platform/solvers/solvers.html>`__

The Cause
----------

A ``solvers.slv`` file in the project root pins the project to a specific solver configuration - the one that
existed when the file was written.

The file is not junk: it is what lets a project select non-default solvers when deployed to AIMMS Cloud. But it
also locks the local project to the versions of that moment, and nothing about the upgrade updates it.

Fixing the Project
-------------------

Either regenerate it or extend it.

**Regenerate** - delete ``solvers.slv``, open the project so the current installation's solvers become available,
set the defaults you want, and export ``solvers.slv`` again.

**Extend** - keep the file and add the new versions through the Solver Configuration window in the IDE, with
**Add**.

On AIMMS Cloud
---------------

Cloud loads the most recent versions of the solvers included in the account's subscription, automatically. Add-on
solvers such as ODH-CPLEX have to be part of the subscription to be available at all.

Keeping the Cloud account's configuration and the development machine's configuration in step is worth doing
deliberately - this mismatch is the usual reason a model behaves differently in the two places.

Not Having to Do This Again
----------------------------

The underlying problem is a hard-coded solver version. Selecting the latest matching one at runtime removes it:

.. code-block:: aimms

    sp_solver := FormatString( "%e", last( indexSolvers | FindString( indexSolvers, "CPLEX" ) ) );
    CurrentSolver('MIP') := StringToElement( AllSolvers, sp_solver );

Place this just before the ``solve`` - and after ``pro::DelegateToServer``, where that is used, so it runs
server-side against the solvers actually available there.

One thing to be aware of: ``last`` over everything matching ``"CPLEX"`` also matches **ODH-CPLEX**, so where both
are present this resolves to the latest ODH-CPLEX. That may be what you want. To match plain CPLEX only:

.. code-block:: aimms

    sp_solver := FormatString( "%e",
        last( indexSolvers | FindString( indexSolvers, "CPLEX" )
                         and not FindString( indexSolvers, "ODH" ) ) );

With either form, the next AIMMS upgrade needs no change to the model.
