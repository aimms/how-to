Compute a Matrix Inverse With an External Procedure
===================================================

.. meta::
   :description: AIMMS has no matrix-inverse function; linking the Eigen C++ library through an external procedure provides one, with a flag for positive-definite matrices - and a reason to check whether an explicit inverse is needed at all.
   :keywords: matrix inverse, external procedure, Eigen, DLL, Visual Studio, positive definite, isPD, linear algebra, dense matrix, numerical linear algebra

There is no built-in matrix inverse in AIMMS. Where one is genuinely needed, the
`Eigen <https://eigen.tuxfamily.org/dox/GettingStarted.html>`__ C++ linear algebra library provides it through an
external procedure.

.. seealso::

   * `External procedures and functions <https://documentation.aimms.com/language-reference/procedural-language-components/external-procedures-and-functions/index.html>`__

The Pieces
-----------

An example project supplies three:

**CalcInverse** - a small AIMMS project demonstrating the calculation.

**EigenLinearAlgebra** - an AIMMS library wrapping the call to the external procedure.

**src** - a Visual Studio project with the C++ source, which receives the matrix from AIMMS and returns its
inverse.

Building It
------------

The DLL is not shipped; it has to be built. Download Eigen from its
`download page <http://eigen.tuxfamily.org/index.php?title=Main_Page#Download>`__ and copy the ``Eigen``
sub-folder from the package into ``src`` before building in Visual Studio.

That build step is the real cost of this route, and it is worth weighing before starting: the DLL becomes something
the project depends on and something that has to be rebuilt for a new platform or compiler.

The Positive-Definite Flag
---------------------------

``prGetInverse`` takes an ``isPD`` argument. Setting it to 1 for a matrix known to be positive definite selects a
specialized, faster method.

It is worth setting when it is true. It is worth *not* setting when you are unsure, since the specialized method's
correctness depends on the property holding.

How Far It Scales
------------------

Eigen inverts a 1,000 x 1,000 matrix in a couple of seconds. A 10,000 x 10,000 matrix takes considerably longer -
the example project ships data for both, which makes the difference easy to see rather than having to be taken on
trust.

This is dense inversion, and it scales as dense inversion does. For a large sparse matrix it is the wrong tool
regardless of how it is invoked.

Before Computing One at All
----------------------------

Eigen's own documentation puts it plainly: while inverse and determinant are fundamental mathematical concepts, in
*numerical* linear algebra they are not as useful as in pure mathematics.

Most calculations written in terms of an inverse do not need one. Solving ``Ax = b`` is a solve, not an inversion
followed by a multiplication - and the solve is both faster and numerically better behaved. Worth checking what the
inverse is actually feeding before building a DLL to obtain it.

.. spelling:word-list::

   specialized
   isPD
