Tune a Workflow That Solves Many Small Models
=============================================

.. meta::
   :description: Advice written for one large model does not transfer to a workflow solving thousands of small ones; the levers there are asynchronous sessions, concurrency sized to physical cores, in-place GMP modification, and a status file to find where the time actually goes.
   :keywords: asynchronous solve, AsynchronousExecute, solver session, physical cores, logical cores, GMP modification, CreateStatusFile, GenTime, SolutionTime, stopwatch

Most performance guidance assumes one large model. A workflow that solves thousands of small ones has a different
cost structure: no single solve is slow, and the time goes into overheads that barely register on a single large
solve.

Four levers matter there.

.. seealso::

   * :doc:`../611/611-speed-up-mip-solve`: the single-model levers, for contrast.
   * `Managing generated mathematical program instances <https://documentation.aimms.com/language-reference/optimization-modeling-components/implementing-advanced-algorithms-for-mathematical-programs/managing-generated-mathematical-program-instances.html>`__

Solve Asynchronously
---------------------

Solving one model at a time and waiting for each means the process is idle for most of its life. Launch several
solver sessions with :any:`GMP::SolverSession::AsynchronousExecute` and collect results as they complete rather
than blocking on each in turn.

This is the largest single gain available, because it is the only one that puts more than one core to work.

Size Concurrency to Physical Cores
-----------------------------------

How many concurrent solves - and how many threads each solver gets - should be decided against the **physical**
core count, not the logical one.

Independent solver instances competing for the same physical core through its hyperthreads contend more than they
contribute. Oversubscribing logical cores usually makes the batch slower, not faster, which is easy to miss because
the machine looks fully occupied.

Modify the Instance Instead of Regenerating It
-----------------------------------------------

Where the models share a structure and differ only in data - the common case in a batch - generating each one from
scratch pays the full generation cost every time.

The GMP modification functions update an already-generated instance in place: :any:`GMP::Row::SetRightHandSideMulti`
and :any:`GMP::Coefficient::SetMulti` among them. Generate once, modify per instance, and the per-model generation
overhead largely disappears.

Find Out Where the Time Goes First
-----------------------------------

Before any of the above, establish whether generation or solving dominates. On a single large model the answer is
obvious; across thousands of small ones it is not, and the two call for opposite fixes.

Wrap the calls in a stopwatch, and use ``GMP::Instance::CreateStatusFile`` around
:any:`GMP::Instance::Generate` to get a status file exposing the ``GenTime`` and ``SolutionTime`` suffixes per
instance. Summed over the batch, those two numbers say which of the levers above is worth pulling.

.. spelling:word-list::

   hyperthreads
