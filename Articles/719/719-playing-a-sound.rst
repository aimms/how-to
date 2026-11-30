Playing a Sound from AIMMS
==========================

.. meta::
   :description: Shows how to play a WAV file from an AIMMS application on Windows with the Python-Bridge and the Python standard library winsound, and why this only works when AIMMS runs on the user's own computer, not in the browser of a WebUI user on AIMMS Cloud or PRO.
   :keywords: sound, WAV, play sound, winsound, PlaySound, Python-Bridge, pyaimms, beep, notification, desktop, WebUI, browser

Sometimes you want your application to make a sound, for example when a long solve has finished.
This article shows how to play a ``.wav`` file from AIMMS with the **Python-Bridge** and the ``winsound``
module from the Python standard library.

.. important::

    The sound plays on the computer where AIMMS runs. This works when you, or your end user, run the
    application in AIMMS Developer or as a desktop application on Windows. When the application runs on
    AIMMS Cloud or AIMMS PRO, AIMMS runs on a server, and the end user hears nothing.

    WebUI has no supported way to play a sound in the end user's browser. The Python code in this article
    cannot reach the browser either: it runs in the same process as AIMMS.

Prerequisites
-------------

* AIMMS 26.8 or later on Windows, with the Python-Bridge set up as described in :doc:`../689/689-nice-to-meet-you-pyaimms`.
* A ``.wav`` file. ``winsound`` plays WAV files only.

``winsound`` is part of the Python standard library on Windows, so you don't need to add a dependency
to ``pyproject.toml``.

To follow along, download the example project (AIMMS 26.8), which includes a short bird song as sound file:
:download:`719_playing_a_sound.zip <model/719_playing_a_sound.zip>`.

Steps in the Python File
------------------------

Place ``play_sound.py`` in the ``PythonScripts`` subfolder of your project:

.. code-block:: python
    :linenos:

    import os
    import winsound


    def play_wav(filename: str):
        """Plays a WAV file without waiting for it to finish."""
        if not os.path.isfile(filename):
            raise FileNotFoundError(f"Sound file not found: {os.path.abspath(filename)}")
        winsound.PlaySound(filename, winsound.SND_FILENAME | winsound.SND_ASYNC)

Remarks:

* Lines 7-8: ``winsound`` does not report a missing file; you would hear the Windows default sound, or nothing.
  This check gives a clear error message instead, which AIMMS shows in its error messages.
* Line 9: ``SND_ASYNC`` returns directly, so AIMMS continues while the sound plays.
  Without it, AIMMS waits until the sound has finished.

Steps in the AIMMS Project
--------------------------

Load the Python file once, for example in ``PostMainInitialization``:

.. code-block:: aimms
    :linenos:

    py::run_python_script("PythonScripts/play_sound.py");

To play a sound, put the file name in a string parameter, for example ``sp_soundFile``, and pass it to the Python function:

.. code-block:: aimms
    :linenos:

    sp_soundFile :="Sounds/birds.wav";
    py::run_python_statement(formatString("play_wav(r\"%s\")", sp_soundFile));

The ``r`` before the string makes it a raw Python string, so backslashes in a Windows path are not read as
escape characters. The file name is relative to the AIMMS project folder.

.. seealso::

    * :doc:`../689/689-nice-to-meet-you-pyaimms`
    * :doc:`../413/413-sending-email-from-aimms`
    * Python documentation of `winsound <https://docs.python.org/3/library/winsound.html>`_

.. spelling:word-list::

    winsound
    pyaimms
