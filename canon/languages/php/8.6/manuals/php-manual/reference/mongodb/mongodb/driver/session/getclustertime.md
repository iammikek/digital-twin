<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/session/getclustertime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Session::getClusterTime

Returns the cluster time for this session

# Description

    object MongoDB\Driver\Session::getClusterTime()

Returns the cluster time for this session. If the session has not been used for any operation and MongoDB\Driver\Session::advanceClusterTime has not been called, the cluster time will be `null`.

# Parameters

# Return Values

Returns the cluster time for this session, or `null` if the session has no cluster time.

# Errors/Exceptions

# See Also

MongoDB\Driver\Session::advanceClusterTime
