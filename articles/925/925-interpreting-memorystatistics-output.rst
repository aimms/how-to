Interpreting MemoryStatistics Output
====================================

.. meta::
   :description: MemoryStatistics reports two tiers of allocation because AIMMS subdivides a few large OS blocks for its own small allocations; without that model the terms small blocks, system mallocs and really requested cannot be read correctly.
   :keywords: MemoryStatistics, memory manager, small blocks, system malloc, memory waste, peak memory, large blocks, allocation overhead, profiling

The `MemoryStatistics <https://documentation.aimms.com/functionreference/development-support/application-information/memorystatistics.html>`__
reference documents each field it reports. What it does not explain is the memory model that makes several of the
terms meaningful - "small blocks" against "system mallocs", "actually allocated" against "really requested" - and
without that the output reads as a flat list of numbers that do not add up.

.. seealso::

   * :doc:`../612/612-reduce-memory-use`
   * :doc:`../713/713-reclaiming-memory-between-data-instances`

Why There Are Two Tiers
------------------------

Asking the operating system for memory and giving it back is relatively expensive, and it gets more expensive the
more often it happens. AIMMS does an enormous number of very small allocations, so its own memory manager requests
a small number of *large* blocks from the OS and subdivides them internally.

In practice, allocations below 1 KB are served that way - the **small blocks**. Anything larger goes straight to
the OS allocator - the **system mallocs**. Every field in the output belongs to one tier or the other, or
reconciles the two.

Reading the Fields
-------------------

**Small-block activity**

*Number of mallocs/frees performed for small blocks* counts the sub-1 KB operations handled internally, and
*number of bytes in small blocks allocated/explicitly freed* totals them - current usage being allocated minus
freed.

*Total memory allocated for small block use* is different in kind: it is the larger amount physically requested
from the OS to back all of that.

*Percentage memory waste because of small block use* is the gap between those two - block memory held versus
small-block data currently in it. It is called waste, but it is the deliberate price of not making an OS call per
allocation.

**System-level activity**

*Number of system mallocs/frees performed* counts the allocations above 1 KB, which the OS handles directly.

*Number and percentage of large blocks allocated/freed* is how many big OS blocks back the small-block activity.
The ratio is the point: in one real example 65 large blocks backed 206,838 individual small allocations.

*Large blocks freed* commonly stays at 0 in a running model, and that is not a leak. A large block can only go
back to the OS once **every** byte of small-block data inside it has been freed, which rarely happens while the
model is live.

**Reconciling the two**

*Memory actually allocated from OS* is the physical total - small-block backing plus system mallocs.

*Total memory actually requested* is what AIMMS's own code asked for. It is less than or equal to the previous
figure; the difference is the block-allocation overhead.

*Peak memory usage (net physical memory allocated)* is the high-water mark of memory obtained from the OS this
session, and *peak memory usage (really requested memory)* is how much of that peak was genuine data rather than
overhead.

*Average number of bytes in small block / system / all requests* gives the mean allocation size per category,
which is what tells you whether a model's allocation profile sits where the small-block tier helps.

The Practical Reading
----------------------

Read the two categories against each other rather than looking for one number. A high waste percentage with few
large blocks is the memory manager working as designed. A rising *peak really requested* is the model genuinely
needing more data. The two move independently, and only the second is a reason to go looking at the model.

.. spelling:word-list::

   mallocs
   malloc
