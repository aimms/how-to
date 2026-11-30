:orphan:
Storing Project in OneDrive
============================

.. meta::
   :description: Fix the webui.json write error you get when your aimms project is stored in a OneDrive folder, by changing the OneDrive sync settings.
   :keywords: OneDrive, webui.json, error, project folder, sync settings, troubleshooting

Symptom
-----------

The error message:

.. code-block:: none

    awf.state: Problem writing 'MainProject/webui.json' on the server (500: boost::filesystem::create_directory: a file cannot be created when it already exists

By copying the same project to a folder that is not managed by OneDrive, the same error is not reported.


Explanation
------------

Default settings of OneDrive is to download files as you use them, so there is a physical copy of only those files which it thinks are being used. 
This does not always work well with an AIMMS project which is a collection of files and folders. 

If you change your settings to always keep copies on your laptop, you should not have any problem. 
Below is my OneDrive settings and I work on AIMMS projects in this directory. 

Solution
----------

The settings of OneDrive should be such that a copy of a file is always stored on your laptop.
This corresponds to unchecking the option ``Save space and download files as you use them``.

.. image:: images/OneDriveSynSettings.png
    :align: center

