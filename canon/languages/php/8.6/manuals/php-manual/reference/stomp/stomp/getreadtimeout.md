<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/getreadtimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::getReadTimeout

stomp_get_read_timeout

Gets read timeout

# Description

(method):

    array Stomp::getReadTimeout()

:

    array stomp_get_read_timeout(resource $link)

Gets read timeout

# Parameters

# Return Values

Returns an array with 2 elements: sec and usec.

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

var_dump($stomp->getReadTimeout());

/* close connection */
unset($stomp);

?>

    
```

    array(2) {
      ["sec"]=>
      int(2)
      ["usec"]=>
      int(0)
    }

       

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

var_dump(stomp_get_read_timeout($link));

/* close connection */
stomp_close($link);

?>

    
```

    array(2) {
      ["sec"]=>
      int(2)
      ["usec"]=>
      int(0)
    }

       

</div>
