<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::error

stomp_error

Gets the last stomp error

# Description

(method):

    string Stomp::error()

:

    string stomp_error(resource $link)

Gets the last stomp error.

# Parameters

# Return Values

Returns an error string or `false` if no error occurred.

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

var_dump($stomp->error());

if (!$stomp->abort('unknown-transaction', array('receipt' => 'foo'))) {
    var_dump($stomp->error());
}

/* close connection */
unset($stomp);

?>

    
```

    bool(false)
    string(43) "Invalid transaction id: unknown-transaction"

        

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

var_dump(stomp_error($link));

if (!stomp_abort($link, 'unknown-transaction', array('receipt' => 'foo'))) {
    var_dump(stomp_error($link));
}

/* close connection */
stomp_close($link);

?>

    
```

    bool(false)
    string(43) "Invalid transaction id: unknown-transaction"

        

</div>
