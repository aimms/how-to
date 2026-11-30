Detect and End Idle WebUI Sessions
==================================

.. meta::
   :description: The built-in WebUI timeout does not fire when a user leaves an app open without interacting; this article builds an idle monitor with DataChangeMonitor and ScheduleAt that ends such sessions.
   :keywords: idle session, DataChangeMonitor, ScheduleAt, ExitAimms, WebUI, session timeout, user license, PostMainInitialization, AIMMS Cloud

A WebUI session ends on its own when the browser tab is closed, when the browser goes idle, or when the
connection drops. None of those fire when a user opens an app and simply leaves it open. That session keeps
holding a user license and its share of compute for as long as the tab stays there.

The gap is closable from inside the model, by watching for data changes and ending the session when none
arrive for long enough.

.. seealso::

   * :doc:`../342/342-WebUI-Session-Timeout-Extension`: the built-in timeout and what it does and does not cover.

Defining What Counts as Activity
---------------------------------

Activity means a change to something the user could have caused. Monitor the model's own identifiers and
exclude the library internals, which change for reasons of their own:

.. code-block:: aimms

    Set s_identifiersToMonitor {
        SubsetOf   : AllIdentifiers;
        Definition : AllIdentifiers - IdleMonitor - AimmsProLibrary - AimmsWebUI
                     + 'webui::CurrentPageId';
    }

    Parameter p_howLongIdle {
        Unit : s;
    }

Including ``webui::CurrentPageId`` - available through the WebUI State Support experimental feature - makes
page navigation count as activity, so a user reading through pages without editing anything is not treated as
idle.

Checking and Acting
--------------------

.. code-block:: aimms

    Procedure pr_checkIdle {
        Body : {
            if DataChangeMonitorHasChanged("idle_monitor") then
                DataChangeMonitorReset("idle_monitor", s_identifiersToMonitor);
                empty p_howLongIdle;
            else
                p_howLongIdle += 10[s];
                if p_howLongIdle >= 2[minute] then
                    ExitAimms;
                endif;
            endif;

            pr_scheduler;
        }
    }

Each run either resets the monitor and the counter, or advances the counter by the check interval. The
procedure re-schedules itself as its last act, which is what keeps it running:

.. code-block:: aimms

    Procedure pr_scheduler {
        Body : {
            ep_procedure := 'pr_checkIdle';

            ScheduleAt(
                MomentToString( "%c%y-%m-%d %H:%M:%S", [s],
                                CurrentToString("%c%y-%m-%d %H:%M:%S%TZ('UTC')"), 10[s] ),
                ep_procedure );
        }
        ElementParameter ep_procedure {
            Range : AllProcedures;
        }
    }

Start both from ``PostMainInitialization``:

.. code-block:: aimms

    DataChangeMonitorCreate("idle_monitor", s_identifiersToMonitor, 0);
    pr_scheduler;

Before Putting This in Production
----------------------------------

The ten-second interval and two-minute threshold above are illustrative. Both want tuning to the app.

Several things are worth handling before this is safe to switch on:

* **Warn the user first**, in the status bar rather than a pop-up. A blocking dialog stops the app
  registering any further activity, which guarantees the session is judged idle.

* **Skip the scheduler in Developer mode**, checked during ``PostMainInitialization``. Otherwise development
  sessions terminate themselves.

* **Do not end a session that is mid-solve.** An optimization running for several minutes produces no data
  changes and is indistinguishable from an idle user unless you check for it.

* **Back the case up before** :any:`ExitAimms`, so the user can pick up their work when they return.

On AIMMS Cloud, :any:`ExitAimms` leaves the interface showing a "Busy" state. The session is genuinely
terminated regardless.

.. spelling:word-list::

   closable
