<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/client/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Client::\_\_construct

Client constructor

# Description

private

mysql_xdevapi\Client::\_\_construct

Construct a client object.

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Client::__construct` example

</div>

```
<?php
$pooling_options = '{
  "enabled": true,
    "maxSize": 10,
    "maxIdleTime": 3600,
    "queueTimeOut": 1000
}';
$client = mysql_xdevapi\getClient($connection_uri, $pooling_options);
$session = $client->getSession();

   
```

</div>
