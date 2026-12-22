Get more log information
========================

.. meta::
   :description: Turn on detailed aimms logging with LoggerConfig.xml, to find the cause of an error, slow definitions, or where an identifier gets its value.
   :keywords: logging, loggers, LoggerConfig, logcfg, log file, troubleshooting, support, performance, diagnostics

To find out what happens in your app, turn on extra logging with a logger configuration file, ``LoggerConfig.xml``. This
logging comes on top of the :doc:`log files <../313/313-get-log-files>` that aimms writes by default. It helps you answer
questions such as:

- `What happened just before this error? <Read what happened just before an error_>`_
- `I can reproduce the error, but what causes it? <Get more information on a reproducible error_>`_
- `Why are my case files so large, or so slow? <Size and time of case files between data session and solver session_>`_
- `Which definition makes my model slow? <Find out which definitions take time_>`_
- `Which statement changed my parameter? <Find out where an identifier gets its value_>`_
- `How do I get my own messages in the log? <Add your own log lines to the session log_>`_

First, get to know the technique: `how logging works`_, what is in `the LoggerConfig.xml file`_, how to turn on the logging
(`in aimms Developer <Turn on logging in aimms Developer_>`_, `on aimms Cloud <Turn on logging for apps on aimms Cloud_>`_
or `on aimms PRO On-Premise <Turn on logging on aimms PRO On-Premise_>`_), and how to `read the log`_. After that, the
`use cases`_ answer the questions above, one by one.

:download:`Download the LoggerConfig.xml template <LoggerConfig.zip>`.

If you need help, add the log to your question to `aimms User Support <https://www.aimms.com/support/>`_ or on the
`aimms Community <https://community.aimms.com/>`_.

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

#.  **Appenders** define where output can go:

    - ``MyFileAppender``: text file ``log/aimms-log.txt``
    - ``MyXMLFileAppender``: XML file ``log/aimms-log.xml``
    - ``logfile``: session logs of aimms PRO On-Premise
    - ``stdout``: logs of aimms Cloud

    Leave these as they are, unless aimms User Support asks otherwise.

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

#.  Let aimms use the file. There are two alternatives:

    - **In the project folder:** put ``LoggerConfig.xml`` in the project folder, the folder with the ``.aimms`` file.
      Open the project by double-clicking the ``.aimms`` file, or by right-clicking it and selecting the aimms
      release you want. aimms then picks up ``LoggerConfig.xml`` from the project folder.

      Double-clicking and the right-click menu work once the
      `aimms Launcher <https://download.aimms.com/aimms/download/data/AIMMSLauncher/AIMMSLauncher-latest.exe>`_
      has run on your computer.

    - **With** ``--logcfg``: start aimms from the command line, and name a configuration file of your choice with
      the option ``--logcfg``. This is useful when you keep several configurations, for example one per issue,
      when the file is not in the project folder, or when you start aimms from a script:

      .. code-block:: none

          cd /d "C:\Projects\MyApp"
          "%localappdata%\AIMMS\IFA\Aimms\<version>\Bin\aimms.exe" --logcfg "C:\Logging\LoggerConfig-definitions.xml" MyApp.aimms

      Replace ``<version>`` with the folder of the aimms release you use. Start aimms from the project folder, as
      in the first line: the appenders of the template write to ``log/...``, relative to the folder aimms is
      started from.

      aimms 4.79 and older do not pick up ``LoggerConfig.xml`` from the project folder: there, ``--logcfg`` is the
      only way to turn on the logging.

#.  Reproduce the issue. The log is written to ``log/aimms-log.txt`` in the project folder.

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

.. note::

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

Use cases
---------

Read what happened just before an error
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

An error message tells you what went wrong, but not always which steps led to it. The log shows the context:

#.  Set ``AIMMS.Trace.Procedure`` to ``debug``: every procedure call is logged, also inside loops.

#.  When you need the individual statements, set ``AIMMS.Trace.Statement`` to ``trace``. This fills up your disk
    quickly: use it only for a short run.

#.  Run the model until the error occurs, search the log for ``[ERROR]``, and read the lines before it.

Get more information on a reproducible error
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When you can reproduce an error, raise the level of the loggers of the component involved, reproduce the error,
and read or send the log. For example, when communicating data:

- With ODBC data sources: ``AIMMS.Database`` and its child loggers. ``info`` logs per model statement, ``debug``
  per SQL statement and ``trace`` per field.

- With HTTP requests: ``httpclient`` and ``net4cxx``.

Size and time of case files between data session and solver session
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A WebUI data session on aimms Cloud or aimms PRO sends its data to a solver session in a case file, and gets the
results back the same way. The session logs always show the size of each case file and the time needed to transfer
it, without extra logging.

To find out what takes the time within a case file, turn on these loggers:

- ``AIMMS.caseIO.reading.Timings`` at ``trace`` reports the time to read each component of a case file.

- ``AIMMS.caseIO.writing`` and ``AIMMS.caseIO.reading`` at ``trace`` log the file positions, so you can see which
  identifiers take up most of the case file.

Turn the logging on for both sessions, as described above for aimms Cloud or aimms PRO On-Premise.

Find out which definitions take time
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The :doc:`aimms profiler <creating-and-managing-a-model/debugging-and-profiling-an-aimms-model/the-aimms-profiler>` shows how much time statements and definitions take.
When defined parameters use other defined parameters, it can be hard to see in the profiler which definition takes
the time. The logger ``AIMMS.Trace.DataDefinition`` reports the time of each definition evaluation:

#.  Turn on this logger around the part of your model that you want to analyze, with
    `SetLoggerLevel <https://documentation.aimms.com/functionreference/system-interaction/environment-functions/setloggerlevel.html>`_
    (aimms 27.1.3 or later):

    .. code-block:: aimms

        sp_oldLevel := SetLoggerLevel("AIMMS.Trace.DataDefinition", "debug");

        pr_work();  ! The part to analyze.

        SetLoggerLevel("AIMMS.Trace.DataDefinition", sp_oldLevel);

    Here ``sp_oldLevel`` is a string parameter.

#.  Run your model with ``LoggerConfig.xml`` in use, and look in the log for the definitions with the largest
    ``duration``, in milliseconds:

    .. code-block:: none

        [DEBUG] {AIMMS.Trace.DataDefinition} Starting definition evaluation of parameter "p_d"
        [DEBUG] {AIMMS.Trace.DataDefinition} Finishing definition evaluation of parameter "p_d", change_made=1 duration:2.15

Find out where an identifier gets its value
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When an identifier has an unexpected value, the log can show which statements changed its data. For example, for the
parameter ``p_2``:

#.  In ``LoggerConfig.xml``, set the level of ``AIMMS.Identifier.Tracer`` to ``debug``, and start aimms with this file:

    .. code-block:: xml

        <logger name="AIMMS.Identifier.Tracer" >
            <level value="debug"/>
        </logger>

    This logger makes it possible to trace identifiers. It needs this level from the start: aimms decides at the first
    change of an identifier whether that identifier can be traced.

#.  Turn on the logger of the identifier, and the logger of the statements, around the part of your model that you want
    to analyze (aimms 27.1.3 or later):

    .. code-block:: aimms

        sp_oldLevelStatement := SetLoggerLevel("AIMMS.Trace.Statement", "trace");
        sp_oldLevelP2        := SetLoggerLevel("AIMMS.Trace.Identifier.p_2", "trace");

        pr_work();  ! The part to analyze.

        SetLoggerLevel("AIMMS.Trace.Identifier.p_2", sp_oldLevelP2);
        SetLoggerLevel("AIMMS.Trace.Statement", sp_oldLevelStatement);

    Here ``sp_oldLevelStatement`` and ``sp_oldLevelP2`` are string parameters.

#.  Run your model, and search the log for ``Data was changed``:

    .. code-block:: none

        [TRACE] {AIMMS.Trace.Statement} Starting statement execution at line 2 in internal procedure "pr_work"
        [TRACE] {AIMMS.Trace.Identifier.p_2} Data was changed
        [TRACE] {AIMMS.Trace.Statement} Finishing statement execution at line 2 in internal procedure "pr_work"

    The line before it shows where: ``p_2`` was changed by the statement at line 2 of the procedure ``pr_work``.
    A statement that assigns the value that ``p_2`` already has is not logged as a change.

For an identifier in a library, use a dot instead of ``::``. For example, the logger of ``lib::p_2`` is
``AIMMS.Trace.Identifier.lib.p_2``. Also add the logger ``AIMMS.Trace.Identifier.lib`` at level ``debug`` to
``LoggerConfig.xml``. Local identifiers of a procedure cannot be traced.

Add your own log lines to the session log
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When your app runs on aimms Cloud or aimms PRO, that is when ``pro::GetPROEndPoint()`` is not empty, the procedure
``pro::management::LocalLogInfo`` writes a line to the session log. To find your own lines among the lines of
aimms, start each of them with the name of your app:

.. code-block:: aimms
    :linenos:

    File f_appLog {
        Name: "log/MyApp-log.txt";
        Device: Disk;
        Mode: merge;
    }

    Procedure pr_log {
        Arguments: (sp_msg);
        Body: {
            if pro::GetPROEndPoint() then
                pro::management::LocalLogInfo("[MyApp] " + sp_msg);
            else
                put f_appLog ;
                put CurrentToString("%c%y-%m-%d %H:%M:%S"), " [MyApp] ", sp_msg, / ;
                putclose ;
            endif ;
        }
        StringParameter sp_msg {
            Property: Input;
        }
    }

- Line 11: on aimms Cloud or aimms PRO, the line goes to the session log, with the prefix ``[MyApp]``. Search the
  log for ``[MyApp]`` to see only your own lines.

- Lines 13-15: in aimms Developer, the line goes to ``log/MyApp-log.txt`` in the project folder, with a time stamp
  as in the session log. The mode ``merge`` (line 4) appends to the file, and ``putclose`` after each line keeps
  the file complete, even when aimms stops unexpectedly.

See also :doc:`../662/662-writing-to-session-log`.

Related topics
--------------

- :doc:`../313/313-get-log-files`
- :doc:`../310/310-investigate-behavior-pro-job`
- `Data state of a solver session <https://documentation.aimms.com/guardserversession/state-server-session.html>`_
- :doc:`creating-and-managing-a-model/debugging-and-profiling-an-aimms-model/index`
- :any:`miscellaneous/calling-aimms/index`
