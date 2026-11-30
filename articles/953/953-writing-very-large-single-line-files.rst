Writing a Very Large Single-Line File
=====================================

.. meta::
   :description: Memory streams look like the scalable way to build a 130 MB single-line payload and measured roughly six times slower than one WriteToFile call; streams earn their place when the content is genuinely built up over time, not because it is large.
   :keywords: memory stream, dex::WriteToFile, ImportStreamContent, AppendStream, WriteStreamToFile, single-line file, JSON payload, line length, benchmark

AIMMS was designed around output lines of roughly 32 KB, which was generous at the time. A service emitting a
deeply nested single-line payload now routinely needs more than 100 MB on one line.

The instinct is to build it in pieces. Measured, that is the slower option.

.. seealso::

   * `Memory streams <https://documentation.aimms.com/dataexchange/api.html#memory-streams>`__

The Measurement
----------------

Writing the same 130 MB single-line file two ways:

.. csv-table::
   :header: "Approach", "Time"
   :widths: 60, 40

   ":any:`dex::WriteToFile`, content written in one call", "about 12 seconds"
   "Memory streams, appended incrementally", "about 70 seconds"

Roughly six times slower, for the approach that looks more scalable.

The stream version uses three functions - ``dex::ImportStreamContent`` to create a stream with initial contents,
``dex::AppendStream`` to add to it, and ``dex::WriteStreamToFile`` to write the accumulated result. Nothing is wrong
with them; the incremental accumulation is simply not free, and writing once is.

.. note::
   An example project reproducing the benchmark, ``oneLiner.zip``, is attached to the source community thread.

When Streams Are the Right Choice
----------------------------------

The distinction is not size. It is whether the content can be assembled in one place.

Use :any:`dex::WriteToFile` when it can - when the whole payload exists, or can be produced, at the point of
writing. Simpler and faster.

Use memory streams when it genuinely cannot: content built up across several procedure calls, or across a
request-response cycle, where there is no single moment at which the whole thing is in hand.

What not to do is choose streams because the output is large. That reasoning is what the measurement above
contradicts.
