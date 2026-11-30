Quick Start: REST API With Azure Data Lake Storage Gen2
=======================================================

.. meta::
   :description: An end-to-end example combining an AIMMS REST service, Azure Data Lake Storage Gen2, and a Python client - one endpoint that downloads input from ADLS, solves, and uploads results back.
   :keywords: REST API, Azure Data Lake Storage, ADLS Gen2, dex::ServiceName, pro-api, task, Python client, API key, AIMMS Cloud, dex::dls

The pieces of this are each documented on their own: AIMMS REST services, ADLS Gen2 integration, and the
Python client. What follows joins them into one working flow - a REST endpoint that pulls its input from
Azure Data Lake Storage, solves, and writes the results back.

.. seealso::

   The individual building blocks, for the detail this article compresses:

   * `Providing REST APIs <https://documentation.aimms.com/dataexchange/rest-server.html>`__ and
     :doc:`../585/585-AIMMS-server-app`
   * :doc:`../585/585-Python-client`
   * `Azure Data Lake Storage <https://documentation.aimms.com/dataexchange/dls.html>`__,
     :doc:`../594/594-adls-data-integration` and :doc:`../595/595-accessing-the-azure-datalake-externally`

The Endpoint
-------------

The whole exchange lives in one procedure, exposed as a REST endpoint through the ``dex::ServiceName``
annotation:

.. code-block:: aimms

    Procedure pr_endPointSolve {
        Body : {
            ! Fetch the input from ADLS Gen2.
            dex::dls::DownloadFiles( sp_fileSystem, sp_pathPrefix, sp_directory, recursive : 0 );

            dex::ReadFromFile( sp_directory + sp_inputFileName, sp_inputMappingName );

            solve mp_myModel;

            dex::WriteToFile( sp_directory + sp_outputFileName, sp_outputMappingName );

            ! And put the results back.
            dex::dls::UploadFile( sp_fileSystem, sp_directory + sp_outputFileName );
        }
        dex::ServiceName : optimizeEndPoint;
    }

Publish the project to the Cloud account as usual. The annotation value is the name the client calls.

The Client
-----------

Tasks are asynchronous: submitting one returns an id, and the result is collected once its state reaches
``completed``. The API key comes from the cloud portal and needs *task create* permission.

.. code-block:: python

    import json
    import time

    import requests

    URL          = "https://YOURACCOUNT.aimms.cloud/pro-api/v2"
    APP_NAME     = "YOURAPPNAME"
    APP_VERSION  = "YOURVERSION"
    API_KEY      = "YOURAPIKEY"
    SERVICE_NAME = "optimizeEndPoint"   # the dex::ServiceName above

    headers = {"apiKey": API_KEY}

    # Submit. Omit APP_VERSION to run whatever the portal's "latest" tag points at:
    #   f"{URL}/tasks/{APP_NAME}/{SERVICE_NAME}/"
    submit = requests.post(
        f"{URL}/tasks/{APP_NAME}/{APP_VERSION}/{SERVICE_NAME}/", headers=headers
    )
    task_id = submit.json()["id"]

    # Poll until it finishes.
    state = ""
    while state != "completed":
        time.sleep(1)
        state = requests.get(f"{URL}/tasks/{task_id}/", headers=headers).json()["state"]

    print(requests.get(f"{URL}/tasks/{task_id}/response", headers=headers).text)

    # Recent tasks for this app and version.
    tasks = requests.get(
        f"{URL}/tasks",
        headers=headers,
        params={"appName": APP_NAME, "appVersion": APP_VERSION},
    )
    print(json.dumps(tasks.json(), indent=4))

Each task carries more than its state. ``queueTime``, ``runTime``, ``returnCode`` and ``errorMessage`` come
back alongside it, which is enough to monitor externally triggered optimization runs or build a status
dashboard over them without adding anything to the model.

.. spelling:word-list::

   asynchronously
