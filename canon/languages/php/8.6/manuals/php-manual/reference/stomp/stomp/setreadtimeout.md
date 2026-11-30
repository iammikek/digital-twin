<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/setreadtimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::setReadTimeout

stomp_set_read_timeout

Sets read timeout

# Description

(method):

    void Stomp::setReadTimeout(int $seconds, [int $microseconds])

:

    void stomp_set_read_timeout(resource $link, int $seconds, [int $microseconds])

Sets read timeout.

# Parameters

`seconds`  
The seconds part of the timeout to be set.

`microseconds`  
The microseconds part of the timeout to be set.

# Return Values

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

$stomp->setReadTimeout(10);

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

stomp_set_read_timeout($link, 10);

/* close connection */
stomp_close($link);

?>

    
```

</div>
