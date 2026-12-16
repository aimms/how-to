.. warning::
   Please note that the documentation you are currently viewing is for an older version of our technology.
   While it is still functional, we recommend upgrading to our latest and more efficient option to take advantage of all the improvements we've made.

More logging of WinUI published applications
=============================================

.. meta::
   :description: Get detailed logs from a WinUI app that is published on aimms PRO, on the end user's computer, to analyze a problem in that app.
   :keywords: logging, WinUI, published app, aimms PRO, log files, troubleshooting

To get more logging from a WinUI app that is published on aimms PRO, you put a logger configuration file in the folder
where aimms PRO keeps the app on the end user's computer. :doc:`../329/329-more-logging` explains the file and its
loggers.

#.  Run the app once without logging, if this has not been done yet.
    This puts an encrypted copy of the published project on the end user's computer.

#.  Make sure the folder ``c:\temp`` exists. The log files are written there.

#.  Download the ``LoggerConfig.xml`` template from :doc:`../329/329-more-logging`, and unzip it.

#.  In ``LoggerConfig.xml``, redirect the output to ``c:\temp``. The folder of a published app is not a good place
    for logs:

    -   In the appender ``MyFileAppender``, change ``<param name="File" value="log/aimms-log.txt" />`` to
        ``<param name="File" value="c:\temp\aimms-log.txt" />``.

    -   In the final configuration (``<root>``), make sure ``<appender-ref ref="MyFileAppender" />`` is the only
        active ``<appender-ref>`` line.

    -   For an XML log as well: in the appender ``MyXMLFileAppender``, change the ``File`` value to
        ``c:\temp\aimms-log.xml``, and also activate ``<appender-ref ref="MyXMLFileAppender" />``.

#.  Copy ``LoggerConfig.xml`` to the folder ``%localappdata%\AIMMS\PRO\<pro name>\<app name>\<UUID>\``.
    The folder now looks like this:

    .. image:: images/WinUIAppCacheFolder.png
        :align: center
        :alt: The local folder of a published WinUI app, with the LoggerConfig.xml file next to the .aimms file.

#.  Launch the app again from the aimms Portal, and reproduce the issue.

#.  After you close the app, the log is in ``c:\temp\aimms-log.txt`` (and ``c:\temp\aimms-log.xml``).

.. putting a loggerConfig file in an .aimmspack may conflict with settings from the log management system of AIMMS Cloud.
