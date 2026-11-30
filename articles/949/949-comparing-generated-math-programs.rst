Find Why Two Versions of a Project Solve Differently
====================================================

.. meta::
   :description: When two versions of a project solve the same program with the same solver and return different answers, the generated programs differ; constraint listings plus CompLis, a tool bundled with AIMMS Developer, locate exactly where.
   :keywords: constraint listing, CompLis, .lis file, Constraint Listing Variable Values, Listing number precision, diff, generated mathematical program, bounds, ordering differences

Two versions of a project, the same mathematical program, the same solver and version, no time limit hit - and
different solutions. That means the programs AIMMS actually generated differ. The task is finding where.

.. seealso::

   * :doc:`../947/947-git-with-aimms-and-merge-conflicts`
   * :doc:`../136/136-Infeasible-Unbounded`

Step 1: Produce Comparable Listings
------------------------------------

In each version, set these Solvers General options before solving:

.. csv-table::
   :header: "Option", "Set to"
   :widths: 55, 45

   "``Constraint Listing``", "``At every solve`` (or ``At first solve``)"
   "``Constraint Listing Variable Values``", "``Print variable values``"

The second one is worth more than its name suggests: it also prints each variable's upper and lower bounds, and a
changed bound is a common cause of this symptom that a listing without them will not reveal.

The listing goes to the project's ``.lis`` file in the log folder. Two related options:

* ``Constraint Listing Printed When`` set to ``Before solve`` prints the listing beforehand, which saves waiting for
  a solve whose answer you do not need yet.
* ``Listing number precision`` controls the decimals used - the default of 3 can hide a small coefficient
  difference, which is exactly the kind you are looking for here.

Step 2: Compare Them
---------------------

For a small listing with few differences, an ordinary diff tool works.

For a large one, or one differing in many places, use **CompLis** - a tool bundled with the AIMMS Developer
installation, Windows only, in the ``Bin`` folder with its help file in ``Help``. It is not advertised anywhere,
which is the main reason people diff these files by hand.

It is worth using because it understands the structure. It handles listings of 5 GB and more, and where a project
solves several mathematical programs it compares each listing in one file against the corresponding listing in the other,
rather than treating the file as one stream of text.

.. code-block:: none

    complis f1.lis f2.lis

Output goes to ``complis.log``. By default CompLis ignores pure ordering differences - constraints and variables
printed in a different order between the two files - which is what makes the output readable at all.

Running ``complis`` with no arguments lists every option. The two that matter most:

``o``
    Report ordering differences as well.

``b``
    Compare variables' lower and upper bounds too.

Reach for ``b`` early. A difference in bounds rather than in coefficients is the case where the constraint bodies
match perfectly and the answers still differ - and without it, the comparison comes back clean and the puzzle
remains.
