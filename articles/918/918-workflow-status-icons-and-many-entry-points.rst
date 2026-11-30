Status Icons on Workflow Steps, and What to Use Instead of Many Buttons
=======================================================================

.. meta::
   :description: Button widgets cannot be colored or given icons from the model, so twenty status-bearing entry points need a different widget; this covers the alternatives and how to overlay status icons on workflow steps with pageDataState.
   :keywords: workflow panel, pageDataState, status icon, button widget, list widget, item action, side panel tabs, CSS, WebUI

A Button widget has no option to take its color or its icon from AIMMS data. Annotations do not reach it,
because it does not represent model data. So the common requirement - twenty-odd clickable entry points, each
showing a live OK / warning / error status - cannot be built from buttons, and twenty-five buttons would be a
poor interface even if it could.

.. seealso::

   * `Workflow Panels <https://documentation.aimms.com/webui/workflow-panels.html>`__
   * `List Widget <https://documentation.aimms.com/webui/list-widget.html>`__

Choosing by Scale
------------------

**A handful of steps with validation gates.** Use
`Workflow Panels <https://documentation.aimms.com/webui/workflow-panels.html>`__ directly. Status and color
are native to them, and they can block progression on a hard error.

**Many entries.** Use a **table plus item actions**: one row per entry with its description and status, and a
right-click action opening the relevant page. This scales far past individual buttons and brings filtering,
search and saved subset selections with it. Adding an entry becomes adding a row.

**Somewhere in between.** The **List Widget** gives each item its own display text, tooltip, icon, icon color
and active/inactive/hidden state, all controllable from the model - lighter than a table when a table feels
like too much machinery.

**Around ten groups or fewer.** **Side panel tabs** support dynamic labels, icons and colors, and can carry
status while keeping the entry points out of the main view until wanted.

.. note::
   A single left-click on a table cell cannot navigate to a page; it focuses or edits the cell. Item actions,
   on right-click, are the supported way to trigger navigation from a row.

Overlaying Status Icons on Workflow Steps
------------------------------------------

Workflow step items accept a data-driven state through ``pageDataState``. Set it to any word from the model
and target that word in CSS to overlay an icon on the step:

.. code-block:: css

    .workflow-panel .step-item.active.green .icon:after {
        content: "\2713";                  /* check mark */
        position: absolute;
        width: 1rem; height: 1rem;
        border-radius: 50%;
        font-size: .625rem; font-weight: 700; line-height: .9375rem;
        text-align: center;
        background: rgb(77, 196, 9);
        color: #fff;
    }

    .workflow-panel .step-item.active.yellow .icon:after {
        content: "\01C3";                  /* exclamation mark */
        /* ... same box, background: rgb(233, 190, 0) ... */
    }

    .workflow-panel .step-item.active.red .icon:after {
        content: "\2716";                  /* cross */
        /* ... same box, background: rgb(255, 38, 0) ... */
    }

Assigning ``"green"``, ``"yellow"`` or ``"red"`` to a step's ``pageDataState`` from a procedure then puts the
matching badge on that step.

That is enough to build the things this pattern is usually wanted for: a "run all consistency checks" page
action that lights up every step at once, a per-page error list, or a summary page cross-tabulating pages
against their warning and error counts.
