Licensing Database Connection on AIMMS Older Than 4.66
======================================================

.. meta::
   :description: Explains why AIMMS versions older than 4.66 and License Server versions older than 4.0.0.66 fail to reach the AIMMS licensing database, and gives the registry-key workaround plus the permanent fix.
   :keywords: licensing database, encrypted connection, nodelock, License Server, ILSURL, registry key, legacy AIMMS, license activation, AIMMS 3, Paragon Decision Technology

.. warning::

   This article covers **legacy versions only**: AIMMS older than 4.66 and AIMMS License Server older
   than 4.0.0.66. Upgrading to a current AIMMS version and License Server is the permanent fix, and is
   preferable to the workaround below wherever it is possible.

For additional security, AIMMS uses an encrypted connection to its licensing database, from both AIMMS
applications and the AIMMS License Server. Versions released before this change cannot establish that
encrypted connection, so they fail to reach the licensing database. This affects AIMMS versions older
than 4.66 and AIMMS License Server versions older than 4.0.0.66, including AIMMS PRO on-premise.
AIMMS Cloud is not affected.

How the Problem Shows Up
-------------------------

Which moment the failure appears at depends on the license type:

* **Personal nodelock licenses** connect to the licensing database on every use. After 60 days without
  a successful connection, the license is locked. The typical symptom is a connection error when
  opening AIMMS.
* **Machine nodelock licenses**, whether activated in AIMMS or in the License Manager, connect when the
  license comes up for its periodic update.
* **Any online activation or deactivation** requires a database connection, regardless of license type
  or where it is performed.

Fixing an AIMMS License Server Older Than 4.0.0.66
---------------------------------------------------

Install the latest version from the `AIMMS downloads page <https://www.aimms.com/support/downloads/>`__,
running the installer as administrator.

If you have to stay on 4.0.0.66, stop the AIMMS License Server service through the Windows Services
app and apply the AIMMS-side workaround below instead.

Fixing an AIMMS Version Older Than 4.66
----------------------------------------

Point the licensing URL at the new endpoint with a registry key:

#. Open the Registry Editor and navigate to
   ``HKEY_CURRENT_USER\Software\Paragon Decision Technology\Aimms 3``.
#. Right-click the ``Aimms 3`` key, choose **New** and then **Key**, and name it ``SYSTEM``.
#. Inside ``SYSTEM``, right-click and choose **New** and then **String Value**, named ``ILSURL``.
#. Set its value to ``https://license.aimms.com/gsoap/mod_gsoap.dll?InternetLicenseService``.

Fixing AIMMS 3
---------------

For AIMMS versions older than 4, the registry steps above apply as well, but AIMMS 3 first has to be
able to find the existing licenses. Redirect the old data folder to the current one:

#. Close AIMMS.
#. Rename or delete the existing ``C:\ProgramData\Paragon Decision Technology`` folder.
#. From an elevated command prompt, create a directory link:

   .. code-block:: bat

       mklink /D "C:\ProgramData\Paragon Decision Technology" "C:\ProgramData\AIMMS"

Then apply the ``ILSURL`` registry key as described above.

This Is a Temporary Workaround
-------------------------------

The registry key keeps older versions working, but it does not remove the 60-day reconnection
requirement for personal nodelocks, so those licenses still have to be updated in time. Installing an
AIMMS version newer than 4.66 and updating the license there resolves the issue permanently. Current
versions also use HTTPS with TLS 1.3 throughout, so the security benefit extends beyond the licensing
connection alone.

.. seealso::

   * :doc:`../89/89-license-nodelock-error`: troubleshooting single-user nodelock errors on current versions.
   * :doc:`../617/617-nodelock-offline-activation`: activating a nodelock license without an internet connection.

.. spelling:word-list::

   nodelock
   nodelocks
   ILSURL
   Paragon
