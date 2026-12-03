Schedule Regular Jobs with aimms Cloud Tasks
=============================================

.. meta::
   :description: Run an aimms procedure at regular times, like every night or every hour, by scheduling a recurring task on aimms Cloud.
   :keywords: schedule jobs, recurring jobs, scheduled tasks, Tasks, aimms Cloud, DEX, REST service

Some applications need to solve a model at regular times, for example every night or every hour.
On aimms Cloud you do this with a *recurring task*: you expose a procedure in your app as a service,
and aimms Cloud runs that service at the times you set.

.. note::

    For apps on aimms PRO On-Premise, see :doc:`../720/720-regularly-scheduling-jobs-on-prem`.

Prerequisites
-------------

* Your app runs on aimms Cloud and uses the Data Exchange (DEX) library.
* Tasks are enabled for your aimms Cloud account. Tasks need a special "REST" license profile;
  contact aimms Customer Support to enable it.

Expose the procedure as a service
---------------------------------

Give the procedure that does the work the ``dex::ServiceName`` attribute.
The service name is what you select when you schedule the task.

In the example app ``RepetitiveJob``, the procedure ``pr_FriesianTask`` is exposed as the service ``doFriesian``:

.. code-block:: aimms
    :linenos:
    :emphasize-lines: 6

    Procedure pr_FriesianTask {
        Body: {
            pr_Friesian();
            return 1;
        }
        dex::ServiceName: doFriesian;
    }

Here ``pr_Friesian`` does the actual work; in the example it only writes a line to the log.
In your own app, this is the procedure that reads the input data, solves, and stores the results.
A task runs without a user interface, so the procedure must read its own input and store its own results,
for example in a database or in aimms Cloud storage.
For a complete service, including reading the request data and writing a response,
see :doc:`../567/567-aimms-service`.

Then publish the app on aimms Cloud.

Schedule the task in the aimms Portal
-------------------------------------

#.  In the aimms Portal, open the **Tasks** page and click **+ Create task**.

#.  Select the **App name** and **App version**, and enter the **Service name**, here ``doFriesian``.

#.  Set when the task runs:

    * **Schedule for**: the first run, for example tonight at 01:00.
      Alternatively, use **Schedule in** for a delay from now, for example ``2 hours``.
      With neither, the first run starts right away.
    * **Schedule interval**: how often it repeats, for example ``1 day`` or, as in the example, ``10 minutes``.

#.  If your service reads input, upload the input file under **Request data**.
    A service without input needs no request data.

#.  Click **Create**.

.. figure:: images/portal-create-task.png
    :align: center

    A task that runs the service ``doFriesian`` of the app ``RepetitiveJob`` every 10 minutes, starting right away.

The **Tasks** page then lists each run of the task, with its state and its scheduled time.

.. figure:: images/portal-tasks-list.png
    :align: center

    Four completed runs of the recurring task, 10 minutes apart.

For details on each field, see
`Tasks <https://documentation.aimms.com/cloud/newportal-tasks.html>`_ in the aimms Cloud documentation.

Schedule the task through the REST API
--------------------------------------

To schedule a task from a script or another system, use the aimms Cloud Tasks REST API.
Send a ``POST`` request to the create-task endpoint:

* ``https://[account-name].aimms.cloud/pro-api/v2/tasks/{appName}/{appVersion}/{serviceName}``
  runs the service in a specific app version.
* ``https://[account-name].aimms.cloud/pro-api/v2/tasks/{appName}/{serviceName}``
  runs it in the app version tagged as latest.

These query parameters set when the task runs:

* ``scheduleFor``: the time after which the task runs, in the format ``YYYY-MM-DD hh:mm:ss +HH:MM``.
  Without a time zone offset, the time is in UTC.
* ``scheduleIn``: a delay before the task runs, for example ``2 hours`` or ``PT2H``.
* ``scheduleInterval``: the repeat interval, for example ``1 day`` or ``10 minutes``.

For example, this request runs the service ``doFriesian`` of version 1.0.0.00 of the app ``RepetitiveJob``
every 10 minutes, starting right away:

.. code-block:: none

    POST https://[account-name].aimms.cloud/pro-api/v2/tasks/RepetitiveJob/1.0.0.00/doFriesian?scheduleInterval=10 minutes
    apiKey: <your-api-key>

To start the first run tonight at 01:00 Amsterdam time instead, add ``&scheduleFor=2026-12-04 01:00 +01:00``.

Pass your API key in the ``apiKey`` header. The key needs the "Task" scope.
The request body is the service's input; a service without input accepts an empty body.
Without ``scheduleFor`` or ``scheduleIn``, the first run starts right away.
Tools like Postman encode the spaces in the query parameters for you.
The response describes the created task; keep its ``id``, because you need it to stop the task.

.. figure:: images/postman-create-task.png
    :align: center

    The same request in Postman, with the API key in the ``apiKey`` header.

See `Schedule Task(s) <https://documentation.aimms.com/cloud/managing-tasks.html#schedule-task-s>`_
in the aimms Cloud documentation.

Stop a recurring task
---------------------

All runs of a recurring task form a group. To stop the repetition, delete the last scheduled task of the group.
You can do this on the **Tasks** page of the aimms Portal, or through the REST API:
send ``DELETE https://[account-name].aimms.cloud/pro-api/v2/tasks/{id}`` without the ``groupIndex`` query parameter,
and it deletes the last task in the group.

Things to keep in mind
----------------------

* A scheduled task joins the task queue at its scheduled time. When all task slots of your account are in use,
  it waits until a slot is free, so it may start later than scheduled.
* A run may reuse an idle session of the same app. Initialize the data your procedure needs at the start of each run,
  instead of relying on what a previous run left behind.

.. seealso::

    * :doc:`../567/567-aimms-service`
    * :doc:`../681/681-vessel-scheduling-services`
    * `Tasks page in the aimms Portal <https://documentation.aimms.com/cloud/newportal-tasks.html>`_
    * `Managing Tasks (REST API) <https://documentation.aimms.com/cloud/managing-tasks.html>`_
