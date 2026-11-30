<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeperconfig/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZookeeperConfig::get

Gets the last committed configuration of the ZooKeeper cluster as it is known to the server to which the client is connected, synchronously

# Description

    string ZookeeperConfig::get([callable $watcher_cb = null], [array $stat = null])

# Parameters

`watcher_cb`  
If nonzero, a watch will be set at the server to notify the client if the node changes.

`stat`  
If not NULL, will hold the value of stat for the path on return.

# Return Values

Returns the configuration string on success, and false on failure.

# Errors/Exceptions

This method emits `ZookeeperException` and its derivatives when parameters count or types are wrong or fail to get configuration.

# Examples

<div id="zookeeperconfig.get.example.basic" class="example">

<div class="title">

ZookeeperConfig::get example

</div>

Get configuration.

```
<?php
$zk = new Zookeeper();
$zk->connect('localhost:2181');
$zk->addAuth('digest', 'timandes:timandes');
$zkConfig = $zk->getConfig();
$r = $zkConfig->get();
if ($r)
  echo $r;
else
  echo 'ERR';
?>

   
```

    server.1=localhost:2888:3888:participant;0.0.0.0:2181
    version=0xca01e881a2

       

</div>

# See Also

ZookeeperConfig::set

ZookeeperConfig::add

ZookeeperConfig::remove

ZookeeperException
