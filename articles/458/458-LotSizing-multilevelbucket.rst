Lot Sizing: Multi level bucket
================================

.. warning::
   This article references outdated technology and is provided for historical purposes only.
   It is not recommended to use this information as a primary source for current projects or documentation. Please refer to the latest documentation for up-to-date information.

.. meta::
   :description: Example project: plan production lot sizes over several levels of a bill of materials, with setup costs and capacity, as a MIP.
   :keywords: example project, lot sizing, multi-level, production planning, setup costs, MIP

Direct download AIMMS Project :download:`MultiLevelBucket.zip <model/MultiLevelBucket.zip>`

.. Go to the example on GitHub: https://github.com/aimms/examples/tree/master/Practical%20Examples/LotSizing/MultiLevelBucket

Problem type:
MIP (medium)

Description:
Lot-sizing problems are production planning problems in which the periods
are a priori, and production of an item in a given period implies some
discrete event such as payment of a cost or the loss of a amount of
production capacity, due to placement of an order, or the set-up, startup,
or changeover of a machine. This is an multi-item, multi-level lot-sizing
problem.

References:
Belvaux, G., L.A. Wolsey, Lotsizelib: A library of models and matrices for
lot-sizing problems, Core discussion paper, Universite Catholique de Louvain,
1999.
