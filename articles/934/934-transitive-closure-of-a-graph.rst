Compute All Descendants in a Directed Graph
===========================================

.. meta::
   :description: AIMMS has no transitive-closure operator, so reaching every descendant rather than only the direct children is an iterative loop that grows the reachable set until an iteration adds nothing.
   :keywords: transitive closure, indexed set, directed graph, descendants, reachability, fixed point, auxiliary set, frontier, graph traversal

Given nodes and a parameter recording direct parent-to-child links, an indexed set of *direct* children is one
assignment. An indexed set of **all** descendants is not: with edges A to B and B to C, the wanted result is
``s_descendants('A') = {B, C}``, and no single expression produces it.

There is no transitive-closure operator, and no loop-free way to write this. It is an iterative computation.

.. seealso::

   * :doc:`../933/933-generating-combinations-of-a-set`

The Loop
---------

Grow the reachable set until it stops growing:

#. Initialise ``s_descendants(i_node)`` to each node's direct children, straight from the edge parameter.

#. On each iteration, fill an auxiliary ``s_frontier(i_node)`` with the direct children of everything currently in
   ``s_descendants(i_node)``, **excluding** what is already there.

#. Add ``s_frontier(i_node)`` into ``s_descendants(i_node)`` and empty the auxiliary set.

#. Stop when an iteration leaves the auxiliary set empty.

.. code-block:: aimms

    s_descendants(i_node) := { j_node | p_edge(i_node, j_node) };

    repeat
        s_frontier(i_node) := { k_node | exists( j_node in s_descendants(i_node)
                                                 | p_edge(j_node, k_node) ) }
                              - s_descendants(i_node);

        break when card( s_frontier(i_node) ) = 0 for all i_node;

        s_descendants(i_node) += s_frontier(i_node);
        empty s_frontier;
    endrepeat;

Why the Exclusion Matters
--------------------------

Step 2's exclusion of nodes already in the set does two things, and only one of them is about speed.

It avoids re-expanding nodes already processed, which is the performance argument. More importantly it guarantees
termination: in a graph with a cycle, without the exclusion the frontier never empties and the loop does not end.
With it, the frontier can only ever shrink toward empty, because there are finitely many nodes to discover.

Cost
-----

Each iteration expands only the newly reached frontier rather than scanning everything again, so the work is
proportional to the edges actually traversed and the iteration count is the graph's depth. That is acceptable for
graphs of moderate size.

For a very large or dense graph, the set of all descendants is itself large - potentially every node for every
node - and the question worth asking before computing it is whether the model needs the full closure or only
reachability between specific pairs.
