Start a Job via AIMMS PRO API using C#
===================================================

.. meta::
   :description: Start a job on aimms Cloud or aimms PRO from a C# program with the aimms PRO API, set up step by step in Microsoft Visual Studio.
   :keywords: PRO API, C#, Visual Studio, start job, aimms Cloud, aimms PRO

.. note::

   The aimms PRO API for Java and C# is a legacy API, superseded by the
   `aimms PRO REST API <https://documentation.aimms.com/cloud/rest-api.html>`_.
   For new apps, use the REST API; see :doc:`/integrations-data-exchange/rest-api/develop-service/index` for a step-by-step guide with Python and VBA clients.

Prerequisites
--------------

#. Get a C# environment for developing applications. Here we assume you're using Visual Studio

    If you don't have Visual Studio installed, you may get it on Microsoft's website: `Install Visual Studio <https://visualstudio.microsoft.com/vs/express/>`_

#. Get `AIMMS PRO API <https://documentation.aimms.com/pro/api.html>`_ via AIMMS Portal

   a. Log into AIMMS Cloud or AIMMS PRO On-Premise

   #. Go to :menuselection:`Help > Getting Started`
   
   #. Download AIMMS PRO API

   #. Move it to a convenient location, and unzip the archive
 

Running the Example
-------------------

#.  First publish the example application.

    You can find the example model in ``.\pro-api-complete\examples\AimmsModel\PROApiExampleApplication.aimms``.
    Create an aimmspack, say ``PROApiExampleApplication.aimmspack``, and publish it on your AIMMS Cloud or AIMMS PRO On-Premise, for instance using the name ``PROApiExampleApplication`` and version ``1``. 

    Adapt application details presented on lines 14 - 30.
    
        .. image:: images/AdaptingConnectionDetailsCS.png
    
        * Line 14, ``PRO_ENDPOINT``: this might also be ``wss://your-cloud-name.cloud.aimms.com``.
        
            #. when connection encrypted, start with ``wss`` (cloud systems are always encrypted).
            
            #. when connection not encrypted, start with ``ws``.
           
        
        * Lines 32-34, ``PRO_ENVIRONMENT``, ``USERNAME``, and ``USER_PASSWORD`` should have been supplied by your AIMMS Cloud or AIMMS PRO On-Premise administrator.
        
        * Lines 38-39, ``PRO_APPLICATION_NAME``, ``PRO_APPLICATION_VERSION``, the name and version of the app as it is published.

#.  Build the application using :menuselection:`Visual Studio Menu > Build > Build`.

#.  Run the application.

Output
------

The output is the same as when using Java. See :doc:`98-starting-job-aimms-pro-api-java`.

.. seealso::

    * `Manual on PRO API <https://documentation.aimms.com/pro/api.html>`_





