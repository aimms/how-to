Start a Job via PRO API using Java
===================================================


.. meta::
   :description: Start a job on aimms Cloud or aimms PRO from a Java program with the aimms PRO API, set up step by step with the JDK and IntelliJ.
   :keywords: PRO API, Java, JDK, start job, aimms Cloud, aimms PRO

.. note::

   The aimms PRO API for Java and C# is a legacy API, superseded by the
   `aimms PRO REST API <https://documentation.aimms.com/cloud/rest-api.html>`_.
   For new apps, use the REST API; see :doc:`/integrations-data-exchange/rest-api/develop-service/index` for a step-by-step guide with Python and VBA clients.

Prerequisites
-------------

#. Get a Java environment for development, such as `IntelliJ IDEA <https://www.jetbrains.com/idea/>`_ . 
   Here we'll assume you're just using the 64-bit version.

#. Get the latest official JDK from the Oracle 
   website: `Download JDK <https://www.oracle.com/java/technologies/javase-jdk11-downloads.html>`_
   More information about JDK can be found in Oracle's 
   documentation: `JDK Documentation <https://docs.oracle.com/en/java/javase/11/>`_

#. Get `AIMMS PRO API <https://documentation.aimms.com/pro/api.html>`_ **via your AIMMS Portal**.

   a. Log into AIMMS Cloud or AIMMS PRO On-Premise

   #. Go to :menuselection:`Help > Getting Started`
   
   #. Download AIMMS PRO API

   #. Move it to a convenient location, and unzip the archive
   
.. note:: If you are on the AIMMS Cloud, you may directly use ``https://your-cloud-name.cloud.aimms.com/api-library/pro-api-complete.zip`` 
   
Running the Example
-------------------

#.  First publish the example application.

    You can find the example model in ``.\pro-api-complete\examples\AimmsModel\PROApiExampleApplication.aimms``.
    Create an aimmspack, say ``PROApiExampleApplication.aimmspack`` and publish it on your AIMMS Cloud or AIMMS PRO On-Premise, for instance using the name ``PROApiExampleApplication`` and version ``1``. 

#.  Start the Java example by opening ``.\pro-api-complete\examples\java\pom.xml`` using IntelliJ IDEA.

    a.  You may note the following message: ``Project SDK is not defined.`` 
        
        To repair:

        i. Click on the :menuselection:`Setup SDK` to the right.
        
        #. Select the latest version without subversion, here ``11``.
        
        #. click ``Ok`` in the dialog.  The message ``Project SDK is not defined.`` should disappear.

        .. image:: images/ProjectSDKIsNotDefinedRepairing.PNG

        
    #.  Adapt application details presented on lines 30 - 39 of ``Program.java`` file.
    
        .. image:: images/AdaptingConnectionDetails.png
    
        * Line 30, ``DEFAULT_ENDPOINT``: this might also be ``wss://your-cloud-name.cloud.aimms.com``.
        
            * when connection is encrypted, start with ``wss`` (cloud systems are always encrypted).
            
            * when connection is not encrypted, start with ``ws``.
        
        * Lines 32-34, ``DEFAULT_ENVIRONMENT``, ``DEFAULT_USERNAME``, and ``DEFAULT_PASSWORD`` should have been supplied by your AIMMS Cloud or AIMMS PRO On-Premise administrator.
        
        * Lines 38-39, ``DEFAULT_APPLICATION_NAME``, ``DEFAULT_APPLICATION_VERSION``, the name and version of the app as it is published.

    #.  Now you can start the demo via :menuselection:`IDEA menu > Run > Run`.

.. _pro-api-java-output:

Output
-------
    
        In the window ``4: Run`` of IDEA, you'll get a log like the one below (shortened):

        .. code-block:: none
            :linenos:

            INFO  - main - Engine                     - ARMI 1.6.8.71
            INFO  - main - ConnectionStore            - initiating connection to 'tcp://localhost:63715'
            INFO  - Thread-0 - TCPProxyServer             - startWebSocketProxy( '/127.0.0.1:63720', 'wss://your-cloud-name.cloud.aimms.com/ws-proxy/backend')
            INFO  - main - Program                    - Current jobs
            INFO  - main - Program                    - App=PROApiExampleApplication 2, Description=BasicScheduleJob, Status=QUEUED, Owner=admin@ROOT, Created=Wed Apr 10 14:27:08 CEST 2019, RunTime=0, QueueTime=-59
            INFO  - main - Program                    - Waiting for job: App=PROApiExampleApplication 2, Description=ScheduleJobAndCheck, Status=QUEUED, Owner=admin@ROOT, Created=Wed Apr 10 14:26:09 CEST 2019, RunTime=0, QueueTime=1
            INFO  - main - Program                    - Waiting for job: App=PROApiExampleApplication 2, Description=ScheduleJobAndCheck, Status=INITIALIZING, Owner=admin@ROOT, Created=Wed Apr 10 14:26:09 CEST 2019, RunTime=0, QueueTime=6
            INFO  - main - Program                    - Ended: App=PROApiExampleApplication 2, Description=ScheduleJobAndCheck, Status=FINISHED, Owner=admin@ROOT, Created=Wed Apr 10 14:26:09 CEST 2019, RunTime=2, QueueTime=6
            INFO  - main - Program                    - Waiting for events on job
            INFO  - DispatcherThread[13] - JobInteractor              - onHandle: ProcedureCall 'notifyClientWithResults'
            INFO  - main - Program                    - procedureCall: notifyClientWithResults
            INFO  - main - Program                    -  argument[{0}], Parameter:
            INFO  - main - Program                    -   [] : 600.0
            INFO  - main - Program                    -  argument[1], StringParameter:
            INFO  - main - Program                    -   [] : 'ThisIsTheResult'
            INFO  - DispatcherThread[15] - JobInteractor              - Scheduling job finish over 1000 ms
            INFO  - Thread-21 - JobInteractor              - onFinished
            INFO  - main - Program                    - job Finished
            INFO  - main - Program                    - TupleValuePair: com.aimms.pro.api.parameter.TupleValuePair@482f8f11
            INFO  - main - Program                    - TupleValuePair: com.aimms.pro.api.parameter.TupleValuePair@1593948d
            INFO  - main - Program                    - Requesting progress report
            INFO  - DispatcherThread[13] - JobInteractor              - onHandle: ProcedureCall 'notifyClientWithProgress'
            INFO  - main - Program                    - procedureCall: notifyClientWithProgress
            INFO  - main - Program                    - Percentage completed = 10.0%, not enough, continueing

            ... repetition removed...

            INFO  - main - Program                    - Requesting progress report
            INFO  - DispatcherThread[14] - JobInteractor              - onHandle: ProcedureCall 'notifyClientWithProgress'
            INFO  - main - Program                    - procedureCall: notifyClientWithProgress
            INFO  - main - Program                    - Percentage completed = 80.0%, enough, so stopping the current tast
            INFO  - DispatcherThread[15] - JobInteractor              - onError: 'while running procedure 'proc_AdvancedInteraction':You have interrupted execution. [error 2014].'
            INFO  - main - Program                    - error: while running procedure 'proc_AdvancedInteraction':You have interrupted execution. [error 2014].
            ERROR - main - Program                    - Could not execute program
            java.lang.IllegalStateException: Could not terminate session
            Caused by: com.aimms.armi.UserException: Session manager error / Cannot terminate session in state 'Finished' [error 1064]
            INFO  - main - Channel                    - close

            Process finished with exit code 0

        Selected remarks about that log:

        * Lines 1-3 are about making the connection.

        * We first execute ``BasicScheduleJob`` which starts an AIMMS job after a delay of 60 seconds.  Note the absence of tracing statements in this procedure, so there isn't anything in our log.

        * Lines 4-5 are about ``ListAllJobs``, there is currently one job  waiting, the job we've just started (because of its initial delay).

        * Lines 6-8 are about ``BasicScheduleJobAndCheck``; we see that the status this jobs moves through the states QUEUED, INITIALIZING, and FINISHED.

        * Lines 9-18 are about ``ScheduleJobAndCheckResult``, the procedure ``notifyClientWithResults`` sends two times a result back from AIMMS.

        * Lines 19-20 show that the data for an AIMMS Parameter is prepared/passed to AIMMS.

        * Lines 21-30 show another procedure ``proc_AdvancedInteraction`` that acts on the interaction with AIMMS.

        * Line 31 logs that via ``notifyClientWithProgress`` a ``stopExecution`` event is sent to AIMMS to stop the execution.

        * Lines 32-39 show how this abnormal termination is handled.


.. seealso::

    * `Manual on PRO API <https://documentation.aimms.com/pro/api.html>`_




   