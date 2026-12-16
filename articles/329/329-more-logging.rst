Get more log information
========================

.. meta::
   :description: Turn on detailed aimms logging with a LoggerConfig.xml file, to analyze an issue or a slow model before you report it to aimms User Support.
   :keywords: logging, loggers, LoggerConfig, logcfg, log file, troubleshooting, support, performance, diagnostics

aimms always writes :doc:`log files <../313/313-get-log-files>`. When you need more detail, for example to
analyze an issue before you report it to `aimms User Support <https://www.aimms.com/support/>`_ or on the
`aimms Community <https://community.aimms.com/>`_, you can turn on extra logging with a logger configuration file,
``LoggerConfig.xml``.

:download:`Download the LoggerConfig.xml template <LoggerConfig.zip>`.

.. note::

    aimms logging resembles `log4j <https://logging.apache.org/log4j/2.x/>`_, but it is not affected by the log4j
    vulnerability: see `Apache log4j vulnerability does not affect aimms
    <https://community.aimms.com/aimms-pro-cloud-platform-43/apache-log4j-vulnerability-does-not-affect-aimms-software-1123>`_.

How logging works
-----------------

Logger
    A tracing facility built into a component of aimms. A logger is named after its component, and a sub-component
    adds a part to the name: ``AIMMS.Trace`` and ``AIMMS.Trace.Procedure``.

Log level
    Every logger and every message has a level. A message is written when its level is equal to or higher than the
    level of its logger. From low to high:

    - ``trace``: intermediate results and where execution is. Needs knowledge of the aimms internals.
    - ``debug``: input echoes and computed results.
    - ``info``: summaries, such as the size of a generated matrix.
    - ``warn``: problems that aimms can continue from.
    - ``error``: problems that the program, the modeler or the user must handle.

Appender
    Where the messages go: a text file, an XML file, the session logs of aimms PRO On-Premise, or the logs of
    aimms Cloud.

.. warning::

    The levels ``trace`` and ``debug`` can slow down your app considerably and fill up your disk. Use them only for
    the loggers you need, for a short run, or when aimms User Support asks you to.

.. _control-of-the-logging:

The LoggerConfig.xml file
-------------------------

The template has three sections:

#.  **Appenders** define where output can go: ``MyFileAppender`` (text file ``log/aimms-log.txt``),
    ``MyXMLFileAppender`` (XML file ``log/aimms-log.xml``), ``logfile`` (aimms PRO On-Premise) and ``stdout``
    (aimms Cloud). Leave these as they are, unless aimms User Support asks otherwise.

#.  **Loggers** set the level per logger. The template lists the most useful loggers, each with a comment on what
    it reports. Change only the loggers that relate to your issue.

#.  **Final configuration** (``<root>``) selects the appenders in use. Exactly one ``<appender-ref>`` line should
    be active; comment out the others with ``<!--`` and ``-->``.

.. _for-logging-in-aimms-developer:

Turn on logging in aimms Developer
----------------------------------

#.  In the final configuration, make ``<appender-ref ref="MyFileAppender"/>`` the only active line. The template
    comes this way.

#.  Change the levels of the loggers you need, and save the file.

#.  Put ``LoggerConfig.xml`` in the project folder: the folder with the ``.aimms`` file.

#.  Open the project by double-clicking the ``.aimms`` file, or by right-clicking it and selecting the aimms
    release you want. aimms then picks up ``LoggerConfig.xml`` from the project folder.

#.  Reproduce the issue. The log is written to ``log/aimms-log.txt`` in the project folder.

Double-clicking and the right-click menu work once the
`aimms Launcher <https://download.aimms.com/aimms/download/data/AIMMSLauncher/AIMMSLauncher-latest.exe>`_ has
run on your computer.

Use a configuration file of your choice with ``--logcfg``
---------------------------------------------------------

With the command line option ``--logcfg`` you tell aimms which logger configuration file to use. This is useful
when you keep several configurations, for example one per issue, when the file is not in the project folder, or
when you start aimms from a script:

.. code-block:: none

    cd /d "C:\Projects\MyApp"
    "%localappdata%\AIMMS\IFA\Aimms\<version>\Bin\aimms.exe" --logcfg "C:\Logging\LoggerConfig-definitions.xml" MyApp.aimms

Replace ``<version>`` with the folder of the aimms release you use. Start aimms from the project folder, as in the
first line: the appenders of the template write to ``log/...``, relative to the folder aimms is started from.

aimms 4.79 and older do not pick up ``LoggerConfig.xml`` from the project folder: there, ``--logcfg`` is the only way
to turn on the logging.

Find out which definitions take time
------------------------------------

The :doc:`aimms profiler <creating-and-managing-a-model/debugging-and-profiling-an-aimms-model/the-aimms-profiler>` shows how much time statements and definitions take.
When defined parameters use other defined parameters, it can be hard to see in the profiler which definition takes
the time. The logger ``AIMMS.Trace.DataDefinition`` reports the time of each definition evaluation:

#.  In ``LoggerConfig.xml``, set the level of ``AIMMS.Trace.DataDefinition`` to ``debug``:

    .. code-block:: xml

        <logger name="AIMMS.Trace.DataDefinition" >
            <level value="debug"/>
        </logger>

#.  Optionally, set ``AIMMS.Trace.Procedure`` to ``info``, so the log also shows which procedure is running.

#.  Run the slow part of your model, and look in the log for the definitions with the largest times.

To limit the size of the log, raise the level of a logger only around the part you analyze, with
`SetLoggerLevel <https://documentation.aimms.com/functionreference/system-interaction/environment-functions/setloggerlevel.html>`_.
For example, to log every procedure call in that part:

.. code-block:: aimms

    sp_OldLevel := SetLoggerLevel("AIMMS.Trace.Procedure", "debug");
    ! ... the statements you want to analyze ...
    SetLoggerLevel("AIMMS.Trace.Procedure", sp_OldLevel);

Here ``sp_OldLevel`` is a string parameter.

Turn on logging for apps on aimms Cloud
---------------------------------------

#.  In the final configuration, make ``<appender-ref ref="stdout"/>`` the only active line.

#.  Change the levels of the loggers you need, and save the file.

#.  Put ``LoggerConfig.xml`` in the project folder, export the project to an ``.aimmspack`` file and publish it.

#.  Run the app and reproduce the issue.

#.  In the aimms Cloud Portal, open the **Sessions** page, right-click the session and choose **Session logs**, which
    you can view and download. See also
    `Managing individual sessions <https://documentation.aimms.com/cloud/newportal-sessions.html#managing-individual-sessions>`_.

This works for WebUI sessions, solver sessions and REST sessions.

Turn on logging on aimms PRO On-Premise
---------------------------------------

For solver sessions and WebUI data sessions, make ``<appender-ref ref="logfile"/>`` the only active line in the final
configuration, and publish the app with ``LoggerConfig.xml`` in the project folder. The session logs are written to
the folder ``Log/Sessions`` in the data folder of aimms PRO.

For WinUI apps that are published on aimms PRO, see :doc:`../364/364-even-more-logging-published-apps`.

Read the log
------------

The logs are written by and for the developers of aimms, so they are not always easy to interpret. An error or
warning in the log does not necessarily mean that something is wrong in your app. When in doubt, send the log to
aimms User Support.

A good start is to search for ``[ERROR]`` and ``[WARN]``, and when one relates to your issue, to read the lines
before it.

Text log
^^^^^^^^

Open ``log/aimms-log.txt`` in a text editor. Each line has the pattern
``date time thread [level] {logger} message``:

.. code-block:: none
    :linenos:

    2019-12-23 10:12:28,689 0x0000598c [WARN] {AIMMS.Compiler.ceattr.AimmsBCIncidentHandler} "guipro::progress::NextCheck" is not present in the interface of its containing library and therefore cannot be referenced from outside this library.
    2019-12-23 10:15:28,986 0x00006358 [DEBUG] {AIMMS.Trace.Procedure} Starting Procedure  MainInitialization
    2019-12-23 10:15:28,986 0x00006358 [DEBUG] {AIMMS.Trace.Procedure} Starting Procedure  gss::pr_SeenErrorsAreHandled
    2019-12-23 10:15:29,010 0x00006358 [DEBUG] {AIMMS.Trace.Procedure} Finishing Procedure gss::pr_SeenErrorsAreHandled

- Line 1 is a warning of the compiler: the procedure ``guipro::progress::NextCheck`` is used outside its library.
  The aimms IDE shows the same message.

- Lines 2-4 come from the logger ``AIMMS.Trace.Procedure`` at level ``debug``: every procedure call is logged.

XML log
^^^^^^^

To filter the log per logger, make ``<appender-ref ref="MyXMLFileAppender"/>`` the only active line in the final
configuration, and open ``log/aimms-log.xml`` in a log viewer such as `Log4View <https://www.log4view.com/>`_.
Its community edition opens one log file at a time.

.. image:: images/log4view.png
    :align: center
    :alt: Log4View showing an aimms XML log, with the context menu to show or hide the messages of a logger.

Related topics
--------------

- :doc:`../313/313-get-log-files`
- :doc:`../310/310-investigate-behavior-pro-job`
- `Data state of a solver session <https://documentation.aimms.com/guardserversession/state-server-session.html>`_
- :doc:`creating-and-managing-a-model/debugging-and-profiling-an-aimms-model/index`
- :any:`miscellaneous/calling-aimms/index`
