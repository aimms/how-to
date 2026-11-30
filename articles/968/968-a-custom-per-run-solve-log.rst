Build a Per-Run Solve Log
=========================

.. meta::
   :description: The solver's own log appends every run to one file and is full of internals; the GMP library exposes the statistics worth recording as functions, so a clean per-run log can be built in the model instead of parsed out.
   :keywords: GMP, GetNumberOfRows, GetNumberOfColumns, GetTimeUsed, GetMemoryUsed, GetIterationsUsed, StopWatch, MemoryInUse, OptionGetString, AllOptions, solve log

A solver's log file appends every run to the same file, so one clean log per run means restarting AIMMS between
runs - and what it contains is solver internals rather than the handful of statistics worth comparing across runs.

Build the log instead of parsing it.

.. seealso::

   * :doc:`../144/144-Stopwatch`
   * :doc:`../925/925-interpreting-memorystatistics-output`

Where the Numbers Come From
----------------------------

Switching from a plain ``SOLVE`` to the GMP library gives call-level access to the statistics as functions:

**Problem size** - :any:`GMP::Instance::GetNumberOfRows` and :any:`GMP::Instance::GetNumberOfColumns`, or
equivalently the ``.NumberOfConstraints`` and ``.NumberOfVariables`` suffixes on the mathematical program.

**Solve performance** - :any:`GMP::Solution::GetTimeUsed`, :any:`GMP::Solution::GetMemoryUsed` for peak memory, and
:any:`GMP::Solution::GetIterationsUsed`.

**Wall-clock time across the whole procedure**, not only the solve - a ``StopWatch`` in the calling procedure.
The two measure different things, and the gap between them is usually where the interesting time is.

**Memory in general** - :any:`MemoryInUse`, or ``MemoryStatistics`` from the System Library where more detail is
wanted.

Recording Which Settings Were Used
-----------------------------------

A log of results without the settings that produced them is hard to compare later. Read options with
:any:`OptionGetString` and :any:`OptionGetValue`, and look up exact names in the predeclared set :any:`AllOptions`.

For something like which method was used, one string parameter can serve twice - set the option from it, and write
the same value to the log:

.. code-block:: aimms

    sp_method := "barrier";

    OptionSetString( 'CPLEX_22_1::LPMethod', sp_method );
    ! ... solve ...
    ! ... then write sp_method into the log row

That keeps the log honest. Reading the option back after setting it is the alternative, but a log built from a
separate literal is a log that can disagree with what actually ran.

Why This Is Worth the Work
---------------------------

One row per run, in the columns you chose, in a file per run. It compares across runs without parsing, it survives
a solver upgrade changing its log format, and it records the settings alongside the results - which is what makes a
series of runs interpretable weeks later.
