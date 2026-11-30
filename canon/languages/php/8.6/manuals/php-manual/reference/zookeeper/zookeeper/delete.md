<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::delete

Delete a node in zookeeper synchronously

# Description

    bool Zookeeper::delete(string $path, [int $version = -1])

# Parameters

`path`  
The name of the node. Expressed as a file name with slashes separating ancestors of the node.

`version`  
The expected version of the node. The function will fail if the actual version of the node does not match the expected version. If -1 is used the version check will not take place.

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to delete node.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.delete.example.basic" class="example">

<div class="title">

Zookeeper::delete example

</div>

Delete an existing node.

```
<?php
$zookeeper = new Zookeeper('localhost:2181');
$path = '/path/to/node';
$r = $zookeeper->delete($path);
if ($r)
  echo 'SUCCESS';
else
  echo 'ERR';
?>

   
```

    SUCCESS

       

</div>

# See Also

Zookeeper::create

Zookeeper::getChildren

ZookeeperException
