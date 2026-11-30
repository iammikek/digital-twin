<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/getoperationtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::getOperationTime

Returns the operation time for this session

# Description

    MongoDB\BSON\Timestamp MongoDB\Driver\Session::getOperationTime()

Returns the operation time for this session. If the session has not been used for any operation and MongoDB\Driver\Session::advanceOperationTime has not been called, the operation time will be `null`

# Parameters

# Return Values

Returns the operation time for this session, or `null` if the session has no operation time.

# Errors/Exceptions

# See Also

MongoDB\Driver\Session::advanceOperationTime
