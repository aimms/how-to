When a WebUI Session Actually Terminates
========================================

.. meta::
   :description: Closing a browser tab does not end a WebUI session or run its termination procedures; this explains the five-minute grace period, why emptied parameters appear to keep their data, and how to end a session on demand.
   :keywords: WebUI, session termination, data session, MainTermination, LibraryTermination, FinishSession, ExitAimms, grace period, PRO portal

Termination procedures that appear not to run, and parameters that still hold data after being emptied in
them, both come from the same cause: closing the browser tab does not end the session.

A WebUI session is two communicating processes - one in the user's browser, and a *data session* on the
AIMMS PRO server that holds the model and computes its values. Closing the tab ends the first. The second
stays alive for five minutes.

.. seealso::

   * :doc:`../342/342-WebUI-Session-Timeout-Extension`: changing the timeout, and what "idle" means.

The Grace Period
-----------------

Those five minutes exist for the accidental case. A user who closes the tab by mistake and relaunches the
same app from the PRO portal reconnects to the still-running data session with their data intact.

When the close was deliberate, nothing distinguishes it. The data session simply ends after five minutes,
and only then do ``PreLibraryTermination``, ``LibraryTermination``, ``PreMainTermination`` and
``MainTermination`` run.

This is what makes emptied parameters look untouched. Reopening the app inside that window reconnects to a
session whose termination code has not run yet, so the data is still there - correctly.

Ending a Session Deliberately
------------------------------

Three things change the behavior.

The **timeout itself** is configurable, as described in the article above.

An **administrator** can end a session immediately from the PRO portal, under
:menuselection:`Configuration --> Active Data Sessions`.

Or the application can offer the user a **way out**. A button that ends the data session there and then -
the browser tab stays open, and its content is replaced by the PRO portal page:

.. code-block:: aimms

    Procedure pr_goodBye {
        Body : {
            if pro::GetPROEndPoint() then

                if DirectoryExists("./MainProject/WebUI") then
                    ! A published WebUI application.
                    pro::sessionmanager::FinishSession();
                else
                    ! A published WinUI application.
                    ExitAimms();
                endif;

            else
                ! Running in AIMMS Developer.
                ExitAimms();
            endif;
        }
    }

The three branches matter: the call that ends a WebUI data session is not the one that ends a WinUI session,
and neither applies when the model is running in Developer. Testing for the PRO endpoint first, and then for
the presence of the WebUI folder, is what makes one procedure serve all three.

With this in place the termination procedures run when the user leaves, rather than five minutes later.
