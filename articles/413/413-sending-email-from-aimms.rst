Send an email from aimms
========================

.. image:: https://img.shields.io/badge/Zip-white?style=for-the-badge&logo=github&labelColor=000081&color=1847c9
   :target: https://github.com/aimms/413-sending-email/archive/refs/heads/main.zip

.. image:: https://img.shields.io/badge/Repository-white?style=for-the-badge&logo=github&labelColor=000081&color=1847c9
   :target: https://github.com/aimms/413-sending-email

.. image:: https://img.shields.io/badge/AIMMS-26.8-white?style=for-the-badge&labelColor=009B00&color=00D400

.. image:: https://img.shields.io/badge/WebUI-26.13.2.24-white?style=for-the-badge&labelColor=009B00&color=00D400

.. image:: https://img.shields.io/badge/pyaimms-26.2.2.1-white?style=for-the-badge&labelColor=009B00&color=00D400

.. meta::
   :description: Send an email from an aimms application with the Python-Bridge and Python's smtplib, through an SMTP relay such as Mailjet, with an optional attachment.
   :keywords: email, send email, SMTP, smtplib, Python-Bridge, pyaimms, Mailjet, attachment, Email Client Library, Microsoft Graph

aimms has no built-in function to send email. This article shows how to send an email from your aimms
application with the **Python-Bridge**: the model fills a few string parameters, and a small Python
function sends the email with ``smtplib`` from the Python standard library.

This article assumes that the application runs on your own computer, for example in aimms Developer.
Running it on aimms Cloud is not covered.

.. note::

    The Email Client Library (``EmailClient``, prefix ``email::``) is no longer supported since aimms 24.
    This article replaces it. See also `aimms Product Lifecycle <https://documentation.aimms.com/deprecation-table.html>`_.

Prerequisites
-------------

* aimms 26.8 or later, with the Python-Bridge set up as described in :doc:`../689/689-nice-to-meet-you-pyaimms`:
  a ``pyproject.toml`` file, the ``pyaimms`` repository library, and the ``pyaimms_bridge.py`` connection module.
* An SMTP server that you are allowed to send email through. This can be your company mail server,
  or an email service that offers an SMTP relay, such as `Mailjet <https://www.mailjet.com/>`_, Brevo or SMTP2GO.
  Several of these services have a free plan for a limited number of emails per day.
* The user name and password for that SMTP server. With Mailjet, these are your API key and secret key,
  and the server is ``in-v3.mailjet.com`` on port 587.
  Most email services also require you to verify the sender address before you can send.

The example in this article was developed and tested with Mailjet, using its free plan.

``smtplib`` and ``email`` are part of the Python standard library, so you don't need to add a dependency
to ``pyproject.toml``.

To follow along, download the example project with the Zip button at the top of this page.
Before you run it, set the SMTP environment variables described below, and replace the example sender and
recipient addresses with your own.

Storing the SMTP credentials
----------------------------

Do not put the password in your model or in your Python file. In this example, the Python function reads the
SMTP settings from environment variables:

.. list-table::
   :header-rows: 1

   * - Environment variable
     - Example value
   * - ``SMTP_HOST``
     - ``in-v3.mailjet.com``
   * - ``SMTP_PORT``
     - ``587``
   * - ``SMTP_USER``
     - Your API key, or your mail account
   * - ``SMTP_PASSWORD``
     - Your secret key, or your mail password

On Windows, you can set them as user environment variables in :menuselection:`Settings > System > About >
Advanced system settings > Environment Variables`. A program only sees environment variables that existed when
it started, so close aimms completely and start it again after you set or change them.

Steps in the aimms project
--------------------------

Declare string parameters for the email and for the result:

.. code-block:: aimms
    :linenos:

    StringParameter sp_mailFrom;
    StringParameter sp_mailTo;
    StringParameter sp_mailSubject;
    StringParameter sp_mailBodyHtml;
    StringParameter sp_mailAttachment;
    StringParameter sp_mailStatus;

Load the Python file once, for example in ``PostMainInitialization``:

.. code-block:: aimms
    :linenos:

    py::run_python_script("PythonScripts/send_email.py");

To send an email, fill the string parameters and call the Python function:

.. code-block:: aimms
    :linenos:

    sp_mailFrom       := "planning@example.com";
    sp_mailTo         := "planner@example.com";
    sp_mailSubject    := "Optimization results";
    sp_mailBodyHtml   := "<p>The new plan is ready.</p>";
    sp_mailAttachment := "Output/plan.xlsx";   ! leave empty for no attachment

    py::run_python_statement("send_email()");

    if sp_mailStatus <> "OK" then
        raise error "Sending the email failed: " + sp_mailStatus;
    endif;

To send the email to more than one recipient, separate the addresses in ``sp_mailTo`` with commas.

Steps in the Python file
------------------------

Place ``send_email.py`` in the ``PythonScripts`` subfolder, next to ``pyaimms_bridge.py``:

.. code-block:: python
    :linenos:

    import os
    import smtplib
    from email.message import EmailMessage
    from pathlib import Path

    from PythonScripts.pyaimms_bridge import aimms_model


    def send_email():
        """Sends the email described by the sp_mail* string parameters in AIMMS."""
        try:
            missing = [v for v in ("SMTP_HOST", "SMTP_USER", "SMTP_PASSWORD") if v not in os.environ]
            if missing:
                raise RuntimeError("Environment variable(s) not set: " + ", ".join(missing))

            msg = EmailMessage()
            msg["From"] = aimms_model.sp_mailFrom.data()
            msg["To"] = aimms_model.sp_mailTo.data()
            msg["Subject"] = aimms_model.sp_mailSubject.data()

            html = aimms_model.sp_mailBodyHtml.data()
            msg.set_content("Please view this email in an HTML-capable email client.")
            msg.add_alternative(html, subtype="html")

            attachment = aimms_model.sp_mailAttachment.data()
            if attachment:
                path = Path(attachment)
                msg.add_attachment(path.read_bytes(), maintype="application",
                                   subtype="octet-stream", filename=path.name)

            with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "587"))) as server:
                server.starttls()
                server.login(os.environ["SMTP_USER"], os.environ["SMTP_PASSWORD"])
                server.send_message(msg)

            aimms_model.sp_mailStatus.assign("OK")
        except Exception as e:
            aimms_model.sp_mailStatus.assign(str(e))

Remarks:

* Lines 12-14: stop with a clear message when the SMTP settings are missing.
* Lines 21-23: the email has an HTML body, plus a plain-text fallback for email clients that cannot show HTML.
* Lines 25-29: the attachment is optional. Its path is relative to the aimms project folder.
* Lines 31-34: ``starttls`` encrypts the connection before the password is sent.
* Lines 37-38: any error, such as a wrong password or an unknown host, is passed back to aimms in ``sp_mailStatus``.

Alternative: an email API with the Data Exchange library
--------------------------------------------------------

Instead of SMTP, you can also call the REST API of an email service, such as Microsoft Graph (``sendMail``)
for Microsoft 365, directly from aimms with the HTTP client of the Data Exchange library. You then write the email
as a JSON file and send it with a POST request (``dex::client::NewRequest`` with ``httpMethod: 'POST'``
and a ``requestFile``). This keeps everything inside aimms, but building the JSON body and attachments takes more work.
For the OAuth2 authorization that Microsoft Graph needs, see :doc:`../544/544-dex-and-oauth`.

.. seealso::

    * :doc:`../689/689-nice-to-meet-you-pyaimms`
    * :doc:`../719/719-playing-a-sound`
    * Python documentation of `smtplib <https://docs.python.org/3/library/smtplib.html>`_ and
      `email.message <https://docs.python.org/3/library/email.message.html>`_
    * `Data Exchange library: REST client <https://documentation.aimms.com/dataexchange/rest-client.html>`_

.. spelling:word-list::

    smtplib
    Mailjet
    Brevo
    aimmspy
    pyaimms
