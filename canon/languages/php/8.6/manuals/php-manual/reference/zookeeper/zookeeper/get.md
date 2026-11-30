<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::get

Gets the data associated with a node synchronously

# Description

    string Zookeeper::get(string $path, [callable $watcher_cb = null], [array $stat = null], [int $max_size = 0])

# Parameters

`path`  
The name of the node. Expressed as a file name with slashes separating ancestors of the node.

`watcher_cb`  
If nonzero, a watch will be set at the server to notify the client if the node changes.

`stat`  
If not NULL, will hold the value of stat for the path on return.

`max_size`  
Max size of the data. If 0 is used, this method will return the whole data.

# Return Values

Returns the data on success, and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to get value from node.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.get.example.basic" class="example">

<div class="title">

Zookeeper::get example

</div>

Get value from node.

```
<?php
$zookeeper = new Zookeeper('localhost:2181');
$path = '/path/to/node';
$value = 'nodevalue';
$zookeeper->set($path, $value);

$r = $zookeeper->get($path);
if ($r)
  echo $r;
else
  echo 'ERR';
?>

   
```

    nodevalue

       

</div>

<div id="zookeeper.get.example.stat" class="example">

<div class="title">

Zookeeper::get stat example

</div>

Get node stat info.

```
<?php
$zookeeper = new Zookeeper('localhost:2181');
$path = '/path/to/node';
$stat = [];
$zookeeper->get($path, null, $stat);
var_dump($stat);
?>

   
```

    array(11) {
      ["czxid"]=>
      float(0)
      ["mzxid"]=>
      float(0)
      ["ctime"]=>
      float(0)
      ["mtime"]=>
      float(0)
      ["version"]=>
      int(0)
      ["cversion"]=>
      int(-2)
      ["aversion"]=>
      int(0)
      ["ephemeralOwner"]=>
      float(0)
      ["dataLength"]=>
      int(0)
      ["numChildren"]=>
      int(2)
      ["pzxid"]=>
      float(0)
    }

       

</div>

# See Also

Zookeeper::set

ZookeeperException
