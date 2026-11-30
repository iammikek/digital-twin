<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/getrecvtimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::getRecvTimeout

Return the timeout for this session, only valid if the connections is currently connected (ie. last watcher state is ZOO_CONNECTED_STATE). This value may change after a server re-connect

# Description

    int Zookeeper::getRecvTimeout()

# Parameters

# Return Values

Returns the timeout for this session on success, and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when operation fails.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::\_\_construct

Zookeeper::connect

ZookeeperException
