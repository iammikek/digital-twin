<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/setdebuglevel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::setDebugLevel

Sets the debugging level for the library

# Description

    bool Zookeeper::setDebugLevel(int $logLevel)

# Parameters

`logLevel`  
ZooKeeper log level constants.

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to set debug level.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.setdebuglevel.example.basic" class="example">

<div class="title">

Zookeeper::setDebugLevel example

</div>

Set debugl level.

```
<?php
$r = Zookeeper::setDebugLevel(Zookeeper::LOG_LEVEL_WARN);
if ($r)
  echo 'SUCCESS';
else
  echo 'ERR';
?>
?>

   
```

    SUCCESS

       

</div>

# See Also

ZooKeeper Log Levels

ZookeeperException
