Let Users Download and Re-Upload a Case in WebUI
================================================

.. meta::
   :description: The WebUI Data Manager has no download-and-re-upload feature for case files; this article builds one on PRO central storage, including the creator file that keeps the case writable.
   :keywords: case file, Data Manager, PRO central storage, CaseFileSave, creator file, pro::SaveFileToCentralStorage, read-only case, aimmspack

The WebUI Data Manager lets users save and load cases, but not take one to their own machine and bring it
back later. That can be built on PRO central storage, and there is one non-obvious requirement that decides
whether the result is usable or read-only.

.. seealso::

   * `AIMMS PRO and Data Management <https://documentation.aimms.com/pro/pro-data-man.html>`__
   * :doc:`../387/387-employee-scheduling`: its "Case Manager" page action covers the download and load side.

Why the Case Comes Back Read-Only
----------------------------------

A case in central storage needs a companion *creator* file next to its ``.data`` file:

.. code-block:: none

    <casename>.creator.<username>@<environment>

Without it the case manager cannot establish ownership, so it treats the case as read-only - no delete, no
modify. Nothing reports this; the case simply arrives without its options.

Saving the Case
----------------

Build the path from the PRO functions rather than hard-coding it, so the same code works in any environment,
for any user, in any app:

.. code-block:: aimms

    sp_storagePath := "pro:/UserData/" + pro::GetPROEnvironment + "/"
                      + pro::GetPROUserName + "/Cases/" + pro::ModelName + "/";

    CaseFileSave( sp_storagePath + sp_caseName + ".data", AllIdentifiers );

    sp_creatorFile := sp_caseName + ".creator." + pro::GetPROUserName
                      + "@" + pro::GetPROEnvironment;

    pro::SaveFileToCentralStorage( "creator.template", sp_storagePath + sp_creatorFile );

.. important::
   The last call copies a file, so ``creator.template`` has to exist in the project - and therefore in the
   ``.aimmspack``. An empty file is enough. Without it the call fails at runtime with nothing to copy, and
   the case is saved but not owned.

From there the download and load side is ordinary Download and Upload widget work; the employee scheduling
example above has both wired up. Combining that with the central-storage save gives the full round trip.
