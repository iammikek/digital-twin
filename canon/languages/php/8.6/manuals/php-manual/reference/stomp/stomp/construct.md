<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::\_\_construct

stomp_connect

Opens a connection

# Description

(constructor):

public

Stomp::\_\_construct

string

broker

ini_get("stomp.default_broker_uri")

string

username

string

password

array

headers

:

    resource stomp_connect([string $broker = ini_get("stomp.default_broker_uri")], [string $username], [string $password], [array $headers])

Opens a connection to a stomp compliant Message Broker.

# Parameters

`broker`  
The broker URI

`username`  
The username.

`password`  
The password.

# Return Values

# Changelog

| Version          | Description                       |
|------------------|-----------------------------------|
| PECL stomp 1.0.1 | The `headers` parameter was added |

# Examples

<div class="example">

<div class="title">

</div>

```
<?php

/* connection */
try {
    $stomp = new Stomp('tcp://localhost:61613');
} catch(StompException $e) {
    die('Connection failed: ' . $e->getMessage());
}

/* close connection */
unset($stomp);

?>

    
```

</div>

<div class="example">

<div class="title">

</div>

```
<?php

/* connection */
$link = stomp_connect('ssl://localhost:61612');

/* check connection */
if (!$link) {
    die('Connection failed: ' . stomp_connect_error());
}

/* close connection */
stomp_close($link);

?>

    
```

</div>
