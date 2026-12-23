.. |sp| image:: /Images/icons/StringParameter.png
.. |db| image:: /Images/icons/database.png
.. |proc| image:: /Images/icons/proc.png

Link an SQLite Database to a Project
=========================================

.. meta::
   :description: Install the SQLite ODBC driver and link an SQLite database to your aimms project with a DSN file or a connection string, then check the link.
   :keywords: SQLite, ODBC driver, database, DSN, connection string, database table, data exchange


To read data from an SQLite database with a Database Table identifier |db|, aimms needs an ODBC driver for SQLite. This article explains how to:

#. Install the SQLite driver

#. Connect your SQLite database

#. Verify that you can access it from aimms


Install the SQLite Driver
---------------------------------------

SQLite Driver
^^^^^^^^^^^^^^

Download the driver from the `SQLite ODBC Driver <http://www.ch-werner.de/sqliteodbc>`__ website. Choose the installer that matches your aimms version, not your computer: ``sqliteodbc_w64.exe`` for 64-bit aimms, or ``sqliteodbc.exe`` for 32-bit aimms.

Run the installer and follow the instructions.

.. note:: This driver is open source under a BSD-type license. See the `license terms <http://www.ch-werner.de/sqliteodbc/license.terms>`_ for details.

Verify the Installation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To verify that the driver is installed, type "administrative tools" in the Windows search bar and open the **Administrative Tools** window:

.. image:: images/2odbc.png
    :align: center
    :alt: The Administrative Tools window, with ODBC Data Sources (64-bit) selected

|

Open **ODBC Data Sources (64-bit)** (or 32-bit) and select the :menuselection:`Drivers` tab. The list contains three new drivers: **SQLite ODBC (UTF-8) Driver**, **SQLite ODBC Driver**, and **SQLite3 ODBC Driver**. It may also contain other drivers, such as the ones for Microsoft Access:

.. image:: images/3odbc.png
    :align: center
    :alt: The Drivers tab of the ODBC Data Source Administrator, with the three SQLite drivers in the list

|

.. _download-sqlite-db-sample:

Download an SQLite Database Sample to Test
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To test the connection, use your own SQLite database or download the `Chinook sample database <https://www.sqlitetutorial.net/wp-content/uploads/2018/03/chinook.zip>`_. 
The rest of this article uses this sample, which is named ``chinook.db``.

Connect your SQLite Database to an aimms Identifier
---------------------------------------------------

Generate the Connection File
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To read a database, aimms needs to know which driver to use and where the database is. You can provide this information to a Database Table identifier in three ways:

* A **.dsn file**: a text file that you store on your computer and link to the identifier.
* A **system** ``.dsn`` **file**: a data source that Windows stores for you.
* A **connection string**: the same information as in a ``.dsn`` file, but stored in the aimms application. This is useful when, for instance, the database needs a password and you don't want to enter it each time you open the application or the database.

Generate a ``.dsn`` File Connected to your SQLite Database
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Each database needs its own ``.dsn`` file, and the structure of the file depends on the ODBC driver.

To generate the ``.dsn`` file, select the :menuselection:`File DSN` tab in the ODBC Data Source Administrator, 
and click :menuselection:`Add`. The following window opens:

.. image:: images/4odbc.png
    :align: center
    :alt: The Create New Data Source window, with SQLite3 ODBC Driver selected

|

Select the driver, in this example **SQLite3 ODBC Driver**, and click :menuselection:`Next`.

Enter a name for the ``.dsn`` file. In this example, the name is ``test``.

.. image:: images/5odbc.png
    :align: center
    :alt: The Create New Data Source window, with test as the name of the file data source

|

In the **SQLite3 ODBC Driver Connect** window, browse to your SQLite database. 
In this example, the database is ``chinook.db``.

.. image:: images/6odbc.png
    :align: center
    :alt: The SQLite3 ODBC Driver Connect window, with the path of chinook.db as the database name

|

Click :menuselection:`OK`. The new ``.dsn`` file, ``test`` in this example, is now listed on the :menuselection:`File DSN` tab.

To complete the connection, continue with fill-out-db-table-id_.

Generate a ``.dsn`` System File Connected to your SQLite Database
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

To generate the system ``.dsn`` file, select the :menuselection:`System DSN` tab in the ODBC Data Source Administrator.

* Click :menuselection:`Add`.
* Select **SQLite3 ODBC Driver**, as shown below, and click :menuselection:`Next`.

 
.. image:: images/7odbc.png
    :align: center
    :alt: The Create New Data Source window, with SQLite3 ODBC Driver selected

|

In the **SQLite3 ODBC DSN Configuration** window:

* Enter a name for the data source, in this example ``chinook SQLite3``.
* Enter the location of your SQLite database, in this example ``chinook.db``.
* Click :menuselection:`OK`.

.. image:: images/8odbc.png
    :align: center
    :alt: The SQLite3 ODBC DSN Configuration window, with chinook SQLite3 as the data source name

|

The new data source is now listed on the :menuselection:`System DSN` tab:

.. image:: images/9odbc.png
    :align: center
    :alt: The System DSN tab, with chinook SQLite3 in the list of data sources

|

To complete the connection, continue with `Fill out an aimms Database Table identifier`_.

Create a Connection String
^^^^^^^^^^^^^^^^^^^^^^^^^^

A connection string is stored in a string parameter |sp|. A procedure fills it with the function :aimms:func:`SQLCreateConnectionString`:

* Create a string parameter |sp| named ``ConnectionString``.
* Click **Check, commit, and close**.
* Create a procedure |proc| named ``WriteTheConnectionString``. You can choose another name.
* Open the procedure and enter the following code in its body:

.. code-block:: aimms

    ConnectionString := SQLCreateConnectionString (
        DatabaseInterface              :  'odbc',
        DriverName                     :  "SQLite3 ODBC Driver",
        DatabaseName                   :  "C:\\Data\\chinook.db", !The path of your database
        AdditionalConnectionParameters :  "") ; 


The function returns the connection string that the Database Table identifier uses to find the database. It also has optional arguments for a user name and a password.

For more details, right-click :aimms:func:`SQLCreateConnectionString` in the body
and select :menuselection:`Help On`.

Run the procedure ``WriteTheConnectionString`` to fill the string parameter |sp|. 

.. _fill-out-db-table-id:

Fill out an aimms Database Table identifier
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

This example uses a new aimms project that contains one Database Table, named ``Table1``:

.. image:: images/10aimms.png
    :align: center
    :alt: The attribute window of the Database Table Table1 in aimms Developer, with all attributes empty

|

* Create a Database Table.
* Name it ``Table1``.
* Open the :menuselection:`Data Source` wizard, and follow the steps for your type of link:


+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| Link    Type                      |        Action                                                                                                                                 |
+===================================+===============================================================================================================================================+
| Link with a ``.dsn`` file         | * Choose :menuselection:`Select File Data Source...` in the menu.                                                                             |
|                                   | * Select your DSN file (``test`` in this example).                                                                                            |
|                                   | * Click :menuselection:`Save`.                                                                                                                |
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| Link with a system ``.dsn`` file  | * Choose :menuselection:`Select User/System Data Source...` in the menu.                                                                      |
|                                   | * Select your system data source (``chinook SQLite3`` in this example).                                                                       |
|                                   | * Click :menuselection:`Save`.                                                                                                                |
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| Link with a connection string     | * Choose :menuselection:`Select String Parameter/Connection String...` in the menu.                                                           |
|                                   | * Select the string parameter |sp| that you created (``ConnectionString`` in this example).                                                   |
+-----------------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+



Verify the Database Link
-------------------------

After you link the data source, select a table from it:

* Open the :menuselection:`Table Name` wizard.
* Choose :menuselection:`Select Table/Query Name...` in the menu.
* Check that the list contains the tables of your database. If it doesn't, see the warning below.

.. warning::
    
    When you link with a connection string, you may get the following error message: 

    .. image:: images/11aimms.png
        :align: center
        :alt: Error message: The data source contains no tables or views.

    |
     
    In that case, the connection string may be empty. To check this, right-click the string parameter ``ConnectionString`` and choose :menuselection:`Data...`. It should contain the following string:

    .. code-block:: none


        DRIVER={SQLite3 ODBC Driver};DATABASE=C:\Data\chinook.db;

Example Download
-------------------

To run this example, first install the SQLite ODBC driver, as described in `Install the SQLite driver`_:

:download:`Database read aimms example<model/databaseConnection.zip>`

.. note:: 
    To suggest an improvement to this example, reply to `the post about this article <https://community.aimms.com/aimms-developer-12/how-to-link-an-sqlite-database-to-a-project-47>`_ in the aimms Community.

.. seealso::

    * :doc:`data-communication-components/communicating-with-databases/index`
    * :aimms:func:`SQLCreateConnectionString`  
    * `SQLite ODBC Driver <http://www.ch-werner.de/sqliteodbc/>`_
    * `SQLite Website <https://sqlite.org/index.html>`_
