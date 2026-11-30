<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/addauth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::addAuth

Specify application credentials

# Description

    bool Zookeeper::addAuth(string $scheme, string $cert, [callable $completion_cb = null])

The application calls this function to specify its credentials for purposes of authentication. The server will use the security provider specified by the scheme parameter to authenticate the client connection. If the authentication request has failed: - the server connection is dropped. - the watcher is called with the ZOO_AUTH_FAILED_STATE value as the state parameter.

# Parameters

`scheme`  
The id of authentication scheme. Natively supported: "digest" password-based authentication

`cert`  
Application credentials. The actual value depends on the scheme.

`completion_cb`  
The routine to invoke when the request completes. One of the following result codes may be passed into the completion callback: - ZOK operation completed successfully - ZAUTHFAILED authentication failed

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or operation fails.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.addauth.example.basic" class="example">

<div class="title">

Zookeeper::addAuth example

</div>

Add auth before requesting node value.

```
<?php
$zookeeper = new Zookeeper('localhost:2181');
$path = '/path/to/node';
$value = 'nodevalue';
$zookeeper->set($path, $value);

$zookeeper->addAuth('digest', 'user0:passwd0');
$r = $zookeeper->get($path);
if ($r)
  echo $r;
else
  echo 'ERR';
?>

   
```

    nodevalue

       

</div>

# See Also

Zookeeper::create

Zookeeper::setAcl

Zookeeper::getAcl

ZooKeeper States

ZookeeperException
