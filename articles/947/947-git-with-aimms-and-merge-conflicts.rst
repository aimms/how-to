Git With AIMMS, and Resolving Merge Conflicts
=============================================

.. meta::
   :description: What belongs in the repository, the working practices that stop conflicts arising in an .ams file or webui.json, and how to resolve the ones that do - including the .nch name-change file, which needs its own strategy.
   :keywords: Git, version control, gitignore, aimmspack, ams file, nch file, name change, gitattributes, merge union, webui.json, pages in library, branching, merge conflict

An AIMMS project in Git behaves reasonably once the repository holds the right files and the model is split so two
people are rarely in the same one. The conflicts that remain are mostly in two places, and one of them needs a
strategy of its own.

.. seealso::

   * :doc:`../151/151-version-control-aimmspack-backup`
   * :doc:`../571/571-ci-cd-guide`

What to Commit
---------------

Only what is genuinely the source of truth:

* ``.aimmspack`` files are compiled binaries - not committed.
* ``/backup``, ``/log`` and ``/PROTemp`` - not needed in the repository.
* ``/data`` - normally not, unless it is deliberately providing shared base cases for testing.

Put the rest in a ``.gitignore`` so the exclusion is automatic rather than remembered.

Avoiding the Conflicts
-----------------------

**Give each section, module and local library its own source file.** This is the single most effective practice: it
isolates changes so that someone working on the interface and someone working on the mathematical model are not
editing the same file. See
`Module declaration and attributes <https://documentation.aimms.com/language-reference/advanced-language-components/model-structure-and-modules/module-declaration-and-attributes.html>`__.

The same reasoning applies to ``webui.json``, which is unusually conflict-prone because everything in the interface
touches it. Splitting WebUI pages into libraries gives each its own JSON file - see
`Pages in library support <https://documentation.aimms.com/webui/pages-in-library-support.html>`__.

**Do not move identifiers, sections or declarations without a reason.** A move produces a large diff that is hard
for Git and harder for a reviewer, and it conflicts with anything else touching the same region.

**Keep branches small and short-lived,** and sync them often. A branch that has diverged across many modules is
where the difficult conflicts come from.

Where Conflicts Land
---------------------

**The model source, ``.ams``.** After resolving one by hand, the thing to check for is unbalanced brackets, braces
and ``if``/``endif`` pairs.

**The name-change file, ``.nch``,** which records identifier renames. It conflicts whenever two branches rename or
move things differently. A workable default is to let Git combine both sides:

.. code-block:: none

    *.nch merge=union

in ``.gitattributes``. This also affects old ``.data`` files, which matters less if they are not in active use.

Resolving Them
---------------

An ``.ams`` file is structured much like JSON, so JSON-aware merge tooling helps. A Git GUI with a three-way
base/current/incoming view - SourceTree, TortoiseGit - makes unbalanced brackets and broken ``if`` blocks visible in
a way a two-way diff does not.

For ``.nch`` specifically it is often safer to take one branch as authoritative rather than merging line by line,
since a half-merged rename history is worse than a slightly incomplete one.

.. important::
   After resolving any conflict, reopen the project in AIMMS and let the compiler run. A syntax error left behind by
   a manual merge is cheap to find now and expensive to find later, and nothing in the Git tooling will notice it.
