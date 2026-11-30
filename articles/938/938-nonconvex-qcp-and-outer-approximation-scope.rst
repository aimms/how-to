Non-Convex QCP: What Outer Approximation Cannot Do
==================================================

.. meta::
   :description: Outer Approximation applies only to nonlinear models containing integer variables, so a purely continuous non-convex QCP cannot be routed through it; and a cubic term can sometimes be substituted down to a quadratic one that Gurobi will take.
   :keywords: Outer Approximation, QCP, MIQCP, RMINLP, non-convex, Gurobi, Nonconvex strategy, BARON, cubic term, bilinear, substitution, global optimum

.. code-block:: none

    The generated mathematical program "OA_NLP" has type "QCP" which cannot be changed into "RMINLP".

This is a scope restriction rather than a defect. The **Outer Approximation Algorithm** applies to nonlinear models
that contain integer or binary variables - MINLP, MIQCP, MIQP. A model with only continuous variables generates as
a QCP, and Outer Approximation cannot take it at all.

.. seealso::

   * `The AIMMS Outer Approximation Algorithm <https://documentation.aimms.com/language-reference/optimization-modeling-components/aimms-outer-approximation-algorithm-for-minlp/index.html>`__
   * :doc:`../904/904-linearizing-conditional-logic-in-a-mip`

A Purely Continuous Non-Convex QCP
-----------------------------------

Outer Approximation is out. What remains:

* **BARON** finds a global optimum for a non-convex problem. It is not part of the Academic License.
* **Gurobi** handles non-convex QCP with its ``Nonconvex strategy`` option set to ``Translate``, and needs a
  license applied for separately from Gurobi Optimization.
* **CPLEX** handles non-convex (MI)QP but **not** non-convex (MI)QCP.

And one thing that is not an option: a product ``x*y`` of two continuous variables cannot be linearized. See
:doc:`../904/904-linearizing-conditional-logic-in-a-mip` for why, and for the two narrow exceptions.

.. note::
   Older advice on this topic recommends Octeract, which was free with the Academic License and found global optima
   for non-convex problems. Octeract was deprecated in June 2025 and removed in July 2025 - see the
   `deprecation table <https://documentation.aimms.com/deprecation-table.html>`__. Use one of the alternatives
   above.

Bringing a Cubic Term Down to Quadratic
----------------------------------------

If the model *does* have binary or integer variables and its difficulty is a **cubic** term - a bilinear product
multiplied by a binary, such as ``x(t-1) * y * u`` - substitution can sometimes reduce it to a non-convex MIQCP,
which Gurobi will take.

Introduce a free variable absorbing the purely bilinear part:

.. code-block:: aimms

    ! z absorbs the bilinear sub-product x(t-1)*y
    Constraint DefZ {
        IndexDomain : t;
        Definition  : v_z(t) = ( p_a + v_w * p_d / 2 - v_x(t) ) * v_y;
    }

    Constraint DefX {
        IndexDomain : t;
        Definition  : v_x(t) = v_x(t-1) + p_b * v_z(t-1) * v_u - p_b * p_c(t-1);
    }

with ``v_z`` declared ``Range: free``. What is left is ``v_z(t) * v_u`` - continuous times binary, which is
quadratic rather than cubic.

Two conditions on the result:

* Gurobi's ``Nonconvex strategy`` must be ``Translate``.
* Outer Approximation now applies, since the model has binaries - but on a non-convex MINLP it finds a **local**
  optimum only. BARON is the option for a global one.

.. tip::
   If AIMMS still reports the reformulated model as a general MINLP rather than the MIQCP you expected, check that
   the substitution is written as its own constraint defining the new variable, rather than folded into the
   original expression. Inlined, the cubic term is still there as far as the generator is concerned.
