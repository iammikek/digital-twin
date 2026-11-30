<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/advanceoperationtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::advanceOperationTime

Advances the operation time for this session

# Description

    void MongoDB\Driver\Session::advanceOperationTime(MongoDB\BSON\TimestampInterface $operationTime)

Advances the operation time for this session. If the operation time is less than or equal to the session's current operation time, this function is a no-op.

By using this method in conjunction with MongoDB\Driver\Session::advanceClusterTime to copy the operation and cluster times from another session, you can ensure that operations in this session are causally consistent with the last operation in the other session.

# Parameters

`operationTime`  
The operation time is a logical timestamp. Typically, this value will be obtained by calling MongoDB\Driver\Session::getOperationTime on another session object.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Session::advanceClusterTime

MongoDB\Driver\Session::getClusterTime
