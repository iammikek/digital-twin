<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/getclientid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::getClientId

Return the client session id, only valid if the connections is currently connected (ie. last watcher state is ZOO_CONNECTED_STATE)

# Description

    int Zookeeper::getClientId()

# Parameters

# Return Values

Returns the client session id on success, and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when it could not get client session id.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::\_\_construct

Zookeeper::connect

Zookeeper::getState

ZooKeeper States

ZookeeperException
