Publishing to Offline Servers
==============================

.. meta::
   :description: Publish apps to an aimms PRO server that has no internet access, by putting the repository libraries inside the aimmspack you publish.
   :keywords: aimms PRO, offline server, repository libraries, aimmspack, publish app, local libraries

The `AIMMS Repository Library <https://documentation.aimms.com/library-repository.html>`_ 
places the library resources on the `url <https://library-repository.aimms.com/aimmslibs.all>`_.

When the AIMMS PRO On-Premise server does not have access to this url, then the repository libraries can be included
in the .aimmspack by checking the ``_local_libs`` entry:

.. image:: images/including-local-libs.png
    :align: center

|

By putting these libraries in the ``.aimmspack``, the AIMMS PRO On-Premise server no longer needs to download the AIMMS Libraries in the AIMMS repository them when the ``.aimmspack`` is published.

.. spelling:word-list::
    url
