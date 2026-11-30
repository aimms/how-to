Make the Status Bar Dynamic
===========================

.. meta::
   :description: Why a data{} block cannot drive a dynamic Status Bar, the two constructs that can, and how the choice between a Definition and an explicit assignment shapes a multi-library WebUI project.
   :keywords: status bar, WebUI, data construct, Definition attribute, assignment, indexApplicationExtension, indexStatusBarSpec, pull vs push, library separation

A Status Bar configured with a ``data { }`` block never changes at runtime, however dynamic the string
parameters it references are. The first attempt at a live status bar usually looks like this and does not
work:

.. code-block:: aimms

    StringParameter sp_statusBar {
        IndexDomain : (webui::indexApplicationExtension, webui::indexStatusBarSpec);
        Definition  : {
            data
            {
              ( 1, icon      ) : "aimms-glass",
              ( 1, color     ) : "red",
              ( 1, text      ) : "sp_context",
              ( 1, tooltip   ) : "sp_statusTooltip",
              ( 1, procedure ) : "pr_toggleDeveloper",
              ( 1, state     ) : "Active"
            }
        }
    }

``data { }`` is static by design; it exists for fixed initial data. Inside it, ``"sp_context"`` is the
literal text ``sp_context``, not a reference to the parameter of that name.

.. seealso::

   * `Status Bar documentation <https://documentation.aimms.com/webui/status-bar.html>`__
   * :doc:`../590/590-vessel-scheduling`: a working example of the assignment-based variant below.

Option 1: The Dynamic Construct
--------------------------------

Drop the ``data`` keyword, single-quote the index elements, and leave the identifier references unquoted:

.. code-block:: aimms

    StringParameter sp_statusBar {
        IndexDomain : (webui::indexApplicationExtension, webui::indexStatusBarSpec);
        Definition  : {
            {
              ( '1', 'header'    ) : "",
              ( '1', 'icon'      ) : "aimms-glass",
              ( '1', 'color'     ) : "red",
              ( '1', 'text'      ) : sp_context,
              ( '1', 'tooltip'   ) : sp_statusTooltip,
              ( '1', 'procedure' ) : "pr_toggleDeveloper",
              ( '1', 'state'     ) : "Active"
            }
        }
    }

Two things changed, and both matter. The index elements are now quoted — AIMMS is strict about ``'1'``
versus ``1`` here, and this is the most common thing to get wrong. And ``sp_context`` and
``sp_statusTooltip`` have lost their quotes, which is what turns them from text into references.

The same distinction applies to side panel configuration, and to every other mechanism configured this way.

Option 2: Assign to It Instead
-------------------------------

The alternative is to give the parameter no ``Definition`` at all — just initial data — and write to it:

.. code-block:: aimms

    sp_statusBar('1', 'text') := "My new text";

A parameter carrying a ``Definition`` cannot be assigned to; AIMMS reports an error. The two options are
exclusive.

Which One, and Why It Is Not Only Syntax
-----------------------------------------

This same choice recurs across nearly every WebUI configuration mechanism: page actions, widget actions,
item actions, workflow, menu bar, tooltips, side panels. It is worth deciding deliberately, because it
determines which libraries have to change when the interface changes.

A **Definition is pull-based**. The interface derives its state from wherever that state already lives. In a
project separated into Input, Core, Solve, UI and Reporting libraries, a definition-based status bar reads
``p_dataVerified`` and ``p_solutionObtained`` from those libraries, so redesigning the status bar touches
the UI library and nothing else.

An **assignment is push-based**. The other libraries write into the interface's parameter, which means they
know about it — and redesigning the interface can require changing them too.

There is an efficiency dimension as well, though a smaller one. A definition over a large index domain is
re-evaluated in full whenever anything it depends on changes. For a status bar that is negligible. For
per-row content over a large set, with ``FormatString`` calls in it, it may not be.

As a rule: prefer definitions, for the smaller maintenance surface. Reach for assignments where you
specifically need high-frequency updates targeted at what actually changed.
