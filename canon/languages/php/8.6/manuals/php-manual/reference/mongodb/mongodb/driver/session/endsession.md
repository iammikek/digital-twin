<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/endsession.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::endSession

Terminates a session

# Description

    void MongoDB\Driver\Session::endSession()

This method closes an existing session. If a transaction was associated with this session, the transaction will be aborted. After calling this method, applications should not invoke other methods on the session.

> [!NOTE]
> Sessions are also closed during garbage collection. It should not be necessary to call this method under normal circumstances.

# Parameters

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Manager::startSession

MongoDB\Driver\Session::abortTransaction

MongoDB\Driver\Session::commitTransaction

MongoDB\Driver\Session::startTransaction
