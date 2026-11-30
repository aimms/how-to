Using More Than 64 Logical Cores on Windows
===========================================

.. meta::
   :description: Windows schedules a process within one processor group of at most 64 logical processors, so AIMMS uses no more than 64 on a larger machine; here is the Gurobi workaround, and the measurements that suggest it often is not worth it.
   :keywords: processor group, 64 cores, NUMA, GURO_PAR_PROCGROUPS, gurobi.prm, Read Parameter File, CPXPARAM_CPUmask, threads, Barrier, Linux

On a Windows machine with more than 64 logical processors a single AIMMS process uses at most 64 of them. Windows
organizes processors into *processor groups* of no more than 64 and schedules a process within one group unless the
software is explicitly written to span them.

This is an operating-system limit, not an AIMMS or solver one.

.. seealso::

   * :doc:`../929/929-tuning-many-small-solves`
   * :doc:`../611/611-speed-up-mip-solve`

The Gurobi Workaround
----------------------

Gurobi has an undocumented parameter, ``GURO_PAR_PROCGROUPS``, controlling how many processor groups it spans.
Reaching it from AIMMS goes through a parameter file:

#. Enable the Gurobi project option **Read Parameter File**.
#. Write a plain text file with the settings:

   .. code-block:: none

       Heuristics 0.1
       GURO_PAR_PROCGROUPS 2

#. Save it as ``gurobi.prm`` in the project root, beside the ``.aimms`` file.

.. warning::
   Watch the extension. Windows will silently save the file as ``gurobi.prm.txt``, and a parameter file with the
   wrong name is ignored without any message - which cost one user a good deal of time before it was noticed.

For **CPLEX** there is a ``CPXPARAM_CPUmask`` parameter for NUMA-node control, but AIMMS does not expose it.

Running on **Linux** avoids the question entirely; it does not impose the per-process grouping.

Whether It Helps
-----------------

The measurements do not support doing this by default. Four data points from practice:

* Going from 48 to 96 threads improved the optimality gap of a MIP by about 0.25% within a 24-hour limit, while LP
  models solved with Barrier were about 40% faster.
* Another user, having successfully got Gurobi onto all 128 threads, found their Barrier LP **35% slower** than at
  the default 32.
* A third found the best net LP time using half the available cores - 96 of 192.
* Spreading one MIP across NUMA nodes can cost more than it gains, because data moves over the cross-chip
  interconnect.

AIMMS's own testing suggests gains past roughly 32 threads are limited in general.

So the useful order of work is: measure at the default thread count, measure at a moderate increase, and only then
consider crossing a processor group. Being able to use 128 cores is not evidence that using them is faster.

.. spelling:word-list::

   organizes
