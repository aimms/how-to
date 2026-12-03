.. only:: html

  .. raw:: html

    <style>
      div.duration.docutils.container {
        float: right;
      }
    </style>
 
  .. container:: duration
      
    .. image:: Department_of_Engineering_Full_Colour.svg
        :target: https://www.durham.ac.uk/departments/academic/engineering/


Power Systems Planning - Methods and Applications
======================================================

.. meta::
   :description: An overview of methods and applications of planning in power systems, with pointers to the optimal power flow and unit commitment examples.
   :keywords: power systems, energy planning, optimal power flow, unit commitment, energy modeling, overview

.. warning::
   This article references outdated technology and is provided for historical purposes only. 
   It is not recommended to use this information as a primary source for current projects or documentation. Please refer to the latest documentation for up-to-date information.


In this document a brief overview of methods and applications of planning in power systems is outlined. Normally, power system planning is required for continuous safe and reliable operation of electricity grids as well as energy networks. In electric power systems, depending on the planning timescale, we can have both long-term planning problems concerning investment in infrastructure and procurement of additional capacity, and short-term planning problems concerning the optimisation of the operation of already existing infrastructure and assets within an electricity network. In this section we only consider short-term planning problems which come in two forms depending on their timescale and required outcome: 

#. The *Unit Commitment* (UC) Problem: which concerns with finding an optimum set of committed generators in the system to maintain the system operational security by ensuring enough generation capacity is available to meet demand within a pre-specified timescale. In mathematical terms, the UC problem is essentially a non-linear mixed integer optimisation problem but normally we solve this as a mixed integer linear programme by ignoring voltage constraints and linearising the objective function. 


#. The *Optimal Power Flow* (OPF) Problem: which concerns with finding an optimum generation schedule of committed generators in the system within a pre-specified timescale. The main difference between the OPF and UC problem is that the OPF only concerns with identifying and optimising (for cost) the generation schedule of already committed generators whereas the UC problem concerns with identifying the committed generators in the first place. Similar to the UC problem, the OPF at its core is a non-linear optimisation problem but we can solve the OPF again by ignoring voltage constraints as a linear programme. There may or may not be integer variables in an OPF problem but that mostly depends on the nature of the problem. 

Normally we say that the *UC* and *OPF* problems belong to the class of *Short Term Optimum Operations Planning* problems in power systems planning jargon.

A graphical representation of the various timescales of different power systems planning problems is shown below:

.. _psp-timeline:

.. figure:: images/system_planning_timeline.png 
   :align:  center
   
   Figure 1 - Timelines for various Power System Planning Problems

.. note:: For a more expansive formulation of the power system optimum operations planning problems we suggest reviewing the `MATPOWER - MOST User's Manual <https://matpower.org/docs/MOST-manual.pdf>`__

.. toctree::
   :maxdepth: 1
   :hidden:

   510-opf
   510-unit-commitment

Tutorials
-----------

We have included two AIMMS tutorials for formulating and solving the above power system planning problems (UC and OPF). You can navigate the pages below to find the required tutorials:


* :doc:`510-opf`
* :doc:`510-unit-commitment`


.. note:: The UC tutorial is currently under construction but you can still use the page above to get an idea of the standard formulation of the UC problem which you can implement in AIMMS. 

.. admonition:: Acknowlegment

  .. image:: Department_of_Engineering_Full_Colour.svg
      :target: https://www.durham.ac.uk/departments/academic/engineering/
      :width: 30%
 
  These tutorials were made available thanks to great work of `Dr. Bezhad Kazemtabrizi <https://www.durham.ac.uk/staff/behzad-kazemtabrizi/>`_, `Dr. Mahmoud Shahbazi <https://www.durham.ac.uk/staff/mahmoud-shahbazi/>`_ and `Dr. Abraham Alvarez-Bustos <https://www.linkedin.com/in/aalvarezb/?originalSubdomain=uk>`_ from the Durham University.
  



  