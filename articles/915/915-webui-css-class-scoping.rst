How WebUI CSS Class Scoping Works
=================================

.. meta::
   :description: WebUI puts four layers of CSS classes on a rendered widget - annotation, widget type, widget instance and theme - and knowing which to use is what keeps a custom stylesheet from overreaching or silently doing nothing.
   :keywords: CSS, scoping, specificity, annotation class, tag- prefix, data-widget.uri, theme class, custom stylesheet, DevTools, WebUI styling

A custom WebUI stylesheet fails in one of two ways: it styles more widgets than intended, or it appears to do
nothing at all. Both come from picking the wrong scoping layer. WebUI puts four of them on every rendered
element, and they combine.

.. seealso::

   * `CSS Styling <https://documentation.aimms.com/webui/css-styling.html>`__
   * `Theming <https://documentation.aimms.com/webui/theming.html>`__

The Four Layers
----------------

**1. The annotation, ``.annotation-<your-name>``** — every element carrying that annotation, in every widget
in the application that displays the annotated identifier. This is the broadest useful scope:

.. code-block:: css

    .annotation-over-capacity {
        fill: #FF0099;
    }

Two bar charts and a pie chart showing the same annotated identifier all follow this rule.

**2. The widget type, ``.tag-<widgettype>``** — narrows to one kind of widget:

.. code-block:: css

    .tag-barchart .annotation-over-capacity {
        fill: #FF0099;
    }

Now both bar charts follow it and the pie chart does not. The type keyword is the actual widget type -
``tag-barchart``, ``tag-linechart``, ``tag-table``, ``tag-bubblechart`` and so on. ``.tag-widget`` on its own
matches nothing, which is a common way to end up with a rule that silently does not apply.

**3. The widget instance, ``[data-widget\.uri="..."]``** — narrows to one widget:

.. code-block:: text

    [data-widget\.uri="bar-1"] .annotation-over-capacity {
        fill: #FF0099;
    }

``bar-1`` is affected, ``bar-2`` is not. The backslash is required: without it the dot in the attribute name
is read as a class separator and the selector does not match.

**4. The theme, ``.theme-<name>``** — applies only while that theme is active, which matters when the
application offers a theme switch. ``.theme-aimms`` is the default theme's scope, and prefixing a rule with it
is also a cheap way to add specificity when overriding a built-in style.

Reading the Classes off the Page
---------------------------------

Some widgets - Label and Button among them - carry no data-driven classes at all, because they do not
represent model data. For those, and whenever you are unsure which class actually applies, read it from the
running application: open the browser's developer tools with ``F12``, switch on element selection
(``Ctrl+Shift+C`` in Chrome) and hover the element. The class list and the ``data-widget.uri`` attribute are
both visible there.

Keeping Rules Maintainable
---------------------------

Pick the narrowest layer that expresses the intent, and no narrower. A rule scoped to a widget instance
survives someone adding a second chart; a rule scoped to a column position does not survive someone moving a
column.

Beyond that, keep selectors short. Custom stylesheets depend on internal widget structure, which can be
renamed or re-nested between releases, and a long chain of descendant selectors has more places to break than
a short one.

.. spelling:word-list::

   stylesheet
   stylesheets
