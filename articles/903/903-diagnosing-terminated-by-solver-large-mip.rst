Diagnose "Terminated by Solver" on a Large MIP
==============================================

.. meta::
   :description: Explains how to find out why a large CPLEX MIP stops with solver status Terminated by solver, how to reduce its memory use, and how to keep the best solution found so far with an incumbent callback.
   :keywords: Terminated by solver, CPLEX status file, out of memory, node file, global thread limit, MIP relative gap, incumbent callback, GMP, SetCallbackIncumbent, branch and bound

A large mixed integer program stops with solver status ``Terminated by solver`` well before it reaches
the requested optimality gap - it runs for hours and ends at a gap of, say, 0.1% instead of the 0% that
was asked for. This article walks through finding out why, reducing the memory the solve needs, and
making sure the best solution found up to that point is not thrown away.

The examples use CPLEX, but the approach applies to any solver that writes a status file.

.. seealso::

   * :doc:`../136/136-Infeasible-Unbounded`: what to do when the mathematical program has no solution at all.
   * :doc:`../611/611-speed-up-mip-solve`: general techniques for making a MIP solve faster.

Step 1: Read the Solver Status File
------------------------------------

Do not start with remedies - first make the cause visible. Switch on detailed logging:

.. csv-table::
   :header: "Option", "Set to"
   :widths: 60, 40

   "Solvers General - ``Solver listing messages``", "``All``"
   "CPLEX - ``MIP display``", "``Nth node + info on node cuts``"
   "CPLEX - ``Parameter display``", "``Yes``"

Solve again. The status file is written to the ``log`` subfolder of the project folder, named after the
solver and its version, for example ``CPLEX 22.1.sta``. You can open it from within AIMMS through
**File > Open > Text File**, selecting "All Files" so that ``.sta`` files are listed.

.. warning::

   The status file is cleared every time the project is reopened. Copy it somewhere else immediately
   after the solve you want to analyze.

Two parts of the file matter most: the early section, which reports the model size after presolve, and
the later section, with the node and memory statistics. Read together, they usually show that the solve
ran out of memory - or out of disk space, when node files are being written to disk. That is by far the
most common reason for an early ``Terminated by solver`` on a large MIP.

Step 2: Reduce the Memory the Solve Needs
------------------------------------------

If the status file confirms a memory problem, work through the following, in this order.

#. **Switch on the AIMMS presolver** with the Solvers General option ``Linear presolve``. On some models
   this shrinks the problem that CPLEX has to hold in memory considerably. Compare the model size
   reported in the status file with and without it to see whether it helps on yours.

#. **Write the node file to disk, compressed**, with the CPLEX option ``Node file`` set to
   ``On disk and compressed``. This trades memory for disk, so make sure there is enough free disk space -
   for a large model this can run into tens of gigabytes.

#. **Lower the number of threads** with the CPLEX option ``Global thread limit``, for instance from 28
   down to 16, 12 or 8. Each thread needs its own memory, so fewer threads means a lower peak, but also
   a longer solve. This is a genuine trade-off rather than a free improvement.

   A ``Global thread limit`` of 0 means CPLEX uses one thread per logical core of the machine.

#. **Tighten the formulation** so that fewer branch-and-bound nodes are needed in the first place. This
   is the most work and the most durable fix. Klotz and Newman, *"Practical guidelines for solving
   difficult mixed integer linear programs"* (2013), is a good starting point for the techniques
   involved.

Step 3: Keep the Best Solution Found So Far
--------------------------------------------

When a solve is terminated early, the best integer solution found up to that moment is only available
if you captured it yourself. An **incumbent callback** does that: :any:`GMP::Instance::SetCallbackIncumbent`
installs a procedure that CPLEX calls every time it finds a new integer-feasible solution.

The callback takes one input argument, a solver session, and returns 1 to let the search continue or 0
to stop it. Store the incumbent in the solution repository from within the callback:

.. code-block:: aimms

    ! Procedure IncumbentCallback, argument: sSession (input, AllSolverSessions)

    GMP::Solution::RetrieveFromSolverSession( sSession, 1 );

    return 1 ;

Then install the callback before solving, and afterwards send solution 1 back into the model if the
solve did not finish normally:

.. code-block:: aimms

    myGMP := GMP::Instance::Generate( MyMathProgram );

    GMP::Instance::SetCallbackIncumbent( myGMP, 'IncumbentCallback' );
    GMP::Instance::Solve( myGMP );

    if ( MyMathProgram.SolverStatus = 'TerminatedBySolver' ) then
        GMP::Solution::SendToModel( myGMP, 1 );
    endif;

.. note::

   Watch out for post-solve logic that empties the solution whenever
   ``MyMathProgram.ProgramStatus <> 'Optimal'``. A terminated solve typically leaves a program status of
   ``'IntegerSolution'``, which is a perfectly usable answer, and such logic discards it along with the
   genuinely empty results. Restrict the condition to the cases that really have no solution.

Reading the Numbers
--------------------

Three figures from the progress window and the status file are easy to misread:

* A **relative gap** of 0.08% means the best solution found is within 0.08% of the true optimum, which
  is not known. That corresponds to 99.92% proven optimality, not 99.2%.

* **Nodes (Left: N)** is the number of branch-and-bound nodes that had not been explored yet when the
  solve stopped. A large number here together with a small gap normally means there are many candidate
  solutions between the best bound and the best solution found - not that the search had barely
  started.

* The **objective value** of the best solution does not improve monotonically with time. A long stretch
  without improvement is normal in the later stages of a MIP solve, while the bound keeps tightening.

.. spelling:word-list::

   presolve
   presolver
   Klotz
   Newman
   incumbent
