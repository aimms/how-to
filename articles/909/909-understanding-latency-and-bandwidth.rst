Latency and Bandwidth in AIMMS Cloud Applications
=================================================

.. meta::
   :description: What latency and bandwidth each actually affect in AIMMS Cloud applications, why WebUI and SC Navigator are resilient to both, and which operations degrade first on a poor connection.
   :keywords: latency, bandwidth, network performance, AIMMS Cloud, WebUI, SC Navigator, WinUI, connection quality, data transfer

Customers evaluating AIMMS Cloud or SC Navigator regularly ask how network conditions will affect their
experience, often without distinguishing the two things that could go wrong. They degrade different
operations, and WebUI is not equally sensitive to both.

The Two Are Not the Same
-------------------------

**Latency** is the delay between an action and the response, set by physical distance to the server, the
network in between, and transmission speed. It is what makes interactive operations feel slow.

**Bandwidth** is the rate at which data moves, in Mbps. Too little of it produces slow loading, buffering, or
timeouts, and it shows up worst on large datasets.

What Happens in Practice
-------------------------

Very few users report a meaningful problem with either, including users geographically distant from the
European and US cloud regions. Modern connections are generally good enough that this is not a real
constraint on the large majority of deployments.

The reason is design rather than luck: WebUI, and therefore SC Navigator, minimizes the data moved between
browser and platform. That makes WebUI applications undemanding of bandwidth and workable on connections that
would trouble a heavier client.

On a Poor Connection
---------------------

Where the connection genuinely is subpar, the two problems surface in different places.

**High latency** mainly delays interface operations that involve a round trip, filtering among them. Loading
and saving datasets suffer less than you might expect: the transfer already takes a few seconds, which masks
the added delay.

**Low bandwidth** mainly affects load and save times, and the responsiveness of anything moving a lot of data
at once - rendering a graph with many points, for instance. Tables are paginated, so they stay responsive
even when bandwidth is short.

**WinUI reverses the sensitivity.** It is more affected by low bandwidth and less by high latency than WebUI,
because the application, the model, and sometimes the data have to be downloaded locally, and each solve on
the Cloud platform involves a further transfer.

.. spelling:word-list::

   subpar
   undemanding
