Call an AIMMS Procedure From Python on an Academic License
==========================================================

.. meta::
   :description: Academic and Community Edition licenses do not support headless sessions through AimmsCmd, so calling a procedure from Python goes through the Data Exchange REST API against an interactively open session.
   :keywords: DEX REST API, dex::api::StartAPIService, ListenerPort, dex::ServiceName, RequestParameter, RequestPars, AimmsCmd, headless, Academic License, Python

.. code-block:: none

    Starting up Aimms failed. Program initialization error.

That is what ``AimmsCmd.exe "project.aimms" --run-only someProcedure`` reports on an Academic or Community Edition
license. Headless sessions are deliberately not supported there, and no flag changes it.

The supported route is the Data Exchange library's REST API, which serves requests from an AIMMS session that is
open interactively.

.. seealso::

   * `Providing REST APIs <https://documentation.aimms.com/dataexchange/rest-server.html>`__
   * :doc:`../910/910-quickstart-rest-api-adlsg2`: the same mechanism on Cloud, with a Python client.

Starting the Service
---------------------

.. code-block:: aimms

    Procedure pr_startRestApi {
        Body : {
            dex::api::StopAPIService;
            dex::api::StartAPIService;
        }
    }

Stopping first makes the procedure safe to re-run, which matters during development - starting a service that is
already listening fails.

It listens on ``dex::api::ListenerPort``, 8080 by default.

Exposing a Procedure
---------------------

A ``dex::ServiceName`` annotation makes a procedure reachable. Request parameters arrive through
``dex::api::RequestParameter``, indexed over ``dex::api::reqpar``:

.. code-block:: aimms

    Procedure pr_updateName {
        Body : {
            sp_requestParameters(dex::api::reqpar) := dex::api::RequestParameter(dex::api::reqpar);

            if "newName" in dex::api::RequestPars then
                sp_name := sp_requestParameters('newName');
            endif;
        }
        dex::ServiceName : newName;
    }

with the supporting declaration:

.. code-block:: aimms

    StringParameter sp_requestParameters {
        IndexDomain : dex::api::reqpar;
    }

The membership test against ``dex::api::RequestPars`` before reading is worth keeping. A parameter the caller did
not send is simply absent, and reading it unguarded gives an empty string that is indistinguishable from one the
caller deliberately sent empty.

What This Does and Does Not Give You
-------------------------------------

It gives Python - or anything that speaks HTTP - a way to drive procedures in a running model, which is what the
headless invocation was wanted for.

It does not make the session headless. AIMMS has to be open, and the model has to have started the service, so
this suits development and interactive work rather than unattended scheduling. For scheduled runs the answer is a
license tier that permits headless sessions, not a workaround.
