Reset Every Manually Changed Solver Option
==========================================

.. meta::
   :description: There is no reset-all-options function, and querying a solver-specific option by its unqualified name errors; looping over the options prefixed with the solver's name and comparing each against its default does it.
   :keywords: OptionGetDefaultString, OptionGetString, OptionSetString, OptionGetValue, OptionSetValue, IndexOptions, solver options, reset defaults, keyword option

There is no function that resets the options of a given solver. And querying one by its bare name fails:

.. code-block:: none

    Option not found, or not a numeric option
    The option ... has not been found

because a solver-specific option is named ``CPLEX_22_1::integrality``, not ``integrality``.

.. seealso::

   * `The OPTION statement <https://documentation.aimms.com/language-reference/procedural-language-components/execution-statements/the-option-and-property-statements.html>`__

The Loop
---------

Every option belonging to a solver carries its name as a prefix, which makes them selectable. For each, compare the
current value against the default and set it back only where they differ:

.. code-block:: aimms

    Procedure pr_resetSolverOptions {
        Arguments : (sp_solverName);
        Body      : {
            sp_prefix := sp_solverName + "::";

            for ( IndexOptions | FindString( IndexOptions, sp_prefix ) ) do

                p_res := OptionGetDefaultString( IndexOptions, sp_defKey );

                if p_res then                            ! a keyword option
                    p_res := OptionGetString( IndexOptions, sp_curKey );
                    if p_res and ( sp_defKey <> sp_curKey ) then
                        OptionSetString( IndexOptions, sp_defKey );
                    endif;

                else                                     ! a numeric option
                    p_res := OptionGetValue( IndexOptions, p_low, p_cur, p_def, p_upp );
                    if p_res and ( p_cur <> p_def ) then
                        OptionSetValue( IndexOptions, p_def );
                    endif;
                endif;

            endfor;
        }
    }

Two Details That Matter
------------------------

**Keyword and numeric options need different calls.** ``OptionGetDefaultString`` succeeding is what identifies a
keyword option; where it fails, the option is numeric and ``OptionGetValue`` applies. Branching on that return value
rather than on the option name is what makes the loop cover both without a list.

**Only set where the values differ.** Setting an option to the value it already holds is not free - it marks the
option as explicitly set, which is the state you are trying to clear.

Scope
------

The prefix match is what bounds this to one solver, so calling it with ``"CPLEX_22_1"`` leaves Gurobi's options and
the Solvers General options alone.

That also means the prefix has to be the actual solver name as it appears in ``AllSolvers`` - version and all. See
:doc:`../948/948-solver-version-after-an-upgrade` for getting that name without hard-coding it.
