<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/connect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::connect

Create a handle used to communicate with zookeeper

# Description

    void Zookeeper::connect(string $host, [callable $watcher_cb = null], [int $recv_timeout = 10000])

This method creates a new handle and a zookeeper session that corresponds to that handle. Session establishment is asynchronous, meaning that the session should not be considered established until (and unless) an event of state ZOO_CONNECTED_STATE is received.

# Parameters

`host`  
Comma separated host:port pairs, each corresponding to a zk server. e.g. "127.0.0.1:3000,127.0.0.1:3001,127.0.0.1:3002"

`watcher_cb`  
The global watcher callback function. When notifications are triggered this function will be invoked.

`recv_timeout`  
The timeout for this session, only valid if the connection is currently connected (ie. last watcher state is ZOO_CONNECTED_STATE).

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or could not init instance.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::\_\_construct

ZookeeperException
