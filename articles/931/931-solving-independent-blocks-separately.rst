Solve Independent Blocks of a Model Separately
==============================================

.. meta::
   :description: A model that looks monolithic may decompose into blocks sharing no rows or columns; CreateBlockMatrices detects them and SendToModelSelection lets each be solved on its own instead of as one combined matrix.
   :keywords: CreateBlockMatrices, SendToModelSelection, GMP, block matrix, independent submatrix, decomposition, scenario, period, AIMMS 4.81, solve time

A model built as one matrix for convenience is not necessarily one problem. If its periods, regions or scenarios
share no constraints and no variables, it is several independent problems that happen to have been generated
together - and the solver has to reason across the whole thing anyway.

From AIMMS 4.81.1, two functions detect that structure and act on it.

.. seealso::

   * `GMP::Instance::CreateBlockMatrices <https://documentation.aimms.com/functionreference/algorithmic-capabilities/the-gmp-library/gmp_instance-procedures-and-functions/gmp_instance_createblockmatrices.html>`__
   * `GMP::Solution::SendToModelSelection <https://documentation.aimms.com/functionreference/algorithmic-capabilities/the-gmp-library/gmp_solution-procedures-and-functions/gmp_solution_sendtomodelselection.html>`__

What the Two Functions Do
--------------------------

:any:`GMP::Instance::CreateBlockMatrices` analyzes a generated mathematical program and partitions it into a set of
generated mathematical programs, one per independent block - blocks being groups of rows and columns that share
nothing with each other:

.. code-block:: aimms

    GMP::Instance::CreateBlockMatrices(
        GMP        :  myGMP,
        colSet     :  s_columns,
        blockValue :  p_blockOfColumn,
        prefix     :  "block-" );

:any:`GMP::Solution::SendToModelSelection` then puts each block's solution back into the model, so the blocks can be
solved individually and their solutions combined.

Where It Pays
--------------

The gain is largest exactly where the independence is not obvious from the outside. Two situations recur.

A **scheduling model whose periods are independent** once the linking values are fixed - the "solve all periods at
once, or one by one" question. Rather than deciding by inspection, generate the whole thing and let
``CreateBlockMatrices`` say whether the periods really are separable.

A **multi-scenario model with no coupling constraints**, where the coupling was designed out but the matrix was
still built as one.

In both cases the solver stops searching across constraints that do not exist, and the blocks can be solved
concurrently.

Before Relying on It
---------------------

The speedup depends entirely on the independence being real. A single coupling constraint - a shared capacity
across periods, a non-anticipativity constraint across scenarios - collapses the decomposition to one block, and
the analysis then costs time and returns nothing.

That is the useful part of running it: the block count tells you whether the structure you assumed is the structure
you built.

.. spelling:word-list::

   anticipativity
