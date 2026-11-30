Send and Receive Messages
==============================

.. meta::
   :description: Send and receive messages between data and solver sessions on aimms Cloud with queues: create a queue, listen to it and pass its name.
   :keywords: messages, queues, solver session, data session, aimms Cloud, PRO library

.. https://gitlab.aimms.com/Chris/aimms-how-to/issues/80
.. Nirvana project 0006

.. important:: This article is a follow up of :doc:`80-schedule-jobs`.

In the context of a coherent collection of AIMMS data and server sessions, there should be an option to communicate between these sessions.
AIMMS Cloud provides the concept of queue for this; a session can create a queue and start listening to it. In addition, that session can communicate the name of that queue such that other sessions can also listen to it, or can put messages on it.

This article provides a simple example based on :doc:`80-schedule-jobs`. The essence of this latter article is that server jobs are regularly created. Now suppose we want to monitor the server sessions created and their execution; then these server sessions should have a way of communicating with the WebUI data session. There are several steps needed to realize this:

#.  The queue should be created and listened to by the WebUI data session as illustrated here:

    .. code-block:: aimms
        :linenos:

        ! Create a new queue, with full access for everyone.
        if not sp_DataSessionMessageQueue then

            ! Create the queue
            sp_AuthorizationString := "#7+16777087";
            pro::messaging::CreateQueue(sp_AuthorizationString,sp_DataSessionMessageQueue);

            ! ... and start listening to it.
            pro::messaging::AddQueueToConnection(sp_DataSessionMessageQueue, pro::ListeningConnectionId);
        endif ;

#.  The name of the queue should be communicated to all the server sessions. In the example this is achieved by passing the name of the queue as a procedure argument.

#.  The server sessions should pass messages to the data session.
    Only for the first solver session, ``pro::clientQueueID`` is valid reference to a queue for the data session. 
    This is why all these server sessions post their messages on the queue created in the first step.

#.  When these server sessions pass their message, it should be stored and displayed in the data session.  

A potential implementation can be downloaded :download:`here <downloads/ReceiveMessages.zip>`.

To operate this app, just press the button and watch messages appear.

.. seealso::
    * :doc:`80-schedule-jobs`


