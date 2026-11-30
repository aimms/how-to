.. warning:: 
   Please note that the documentation you are currently viewing is for an older version of our technology. 
   While it is still functional, we recommend upgrading to our latest and more efficient option to take advantage of all the improvements we've made.
   

Enable the Page Manager
==========================

.. meta::
   :description: Enable the Page Manager again in projects that were created with WebUI as the default interface, through the project options.
   :keywords: Page Manager, WinUI, default UI, project options, WebUI, aimms IDE

In AIMMS versions 4.40.1 and higher, WebUI is the default user interface. When creating a new project, AIMMS gives you the option to select a default UI and if WinUI is not selected, the *Page Manager* will not be available in your project. This article outlines how to re-enable the *Page Manager* in your AIMMS project. 

.. image:: images/95-selecting-default-ui.png
   :align: center
   :alt: Setting the default UI when creating a new project

|

Re-Enabling the Page Manager
-----------------------------------------------

Follow the steps below to switch the default UI from WebUI to WinUI and re-enable the *Page Manager*

#. Go to *Settings > Project Options*.
    
   .. image:: images/project-options.jpg
      :align: center

|

#. In *AIMMS Options*, expand the *Project* directory and select *Appearance*.
    
   .. image:: images/appearance-options.jpg
      :align: center

|

#. Select *Default UI* in the top panel and select the *WinUI* radio button in the bottom panel. Click *Apply* and close the *Options* window.
    
   .. image:: images/change-ui.jpg
      :align: center

|

Alternately, you can also click on the option *Options with nondefault value* to see the *Default UI* option there. 

.. image:: images/nondefault-value.png
   :align: center

|

Save your project to save this setting. 

After restarting AIMMS on the project, you can open *Page Manager* with the ``F9`` key or from the menu in *Tools > Page Manager*.
