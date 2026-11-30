<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::commit

stomp_commit

Commits a transaction in progress

# Description

(method):

    bool Stomp::commit(string $transaction_id, [array $headers])

:

    bool stomp_commit(resource $link, string $transaction_id, [array $headers])

Commits a transaction in progress.

# Parameters

`transaction_id`  
The transaction id.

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

/* begin a transaction */
$stomp->begin('t1');

/* send a message to the queue */
$stomp->send('/queue/foo', 'bar', array('transaction' => 't1'));

/* commit */
$stomp->commit('t1');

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
$link = stomp_connect('tcp://localhost:61613');

/* check connection */
if (!$link) {
    die('Connection failed: ' . stomp_connect_error());
}

/* begin a transaction */
stomp_begin($link, 't1');

/* send a message to the queue 'foo' */
stomp_send($link, '/queue/foo', 'bar', array('transaction' => 't1'));

/* commit */
stomp_commit($link, 't1');

/* close connection */
stomp_close($link);

?>

    
```

</div>

# Notes
