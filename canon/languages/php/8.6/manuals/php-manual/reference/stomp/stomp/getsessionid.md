<!-- Source: PHP Documentation, php/doc-en, reference/stomp/stomp/getsessionid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Stomp::getSessionId

stomp_get_session_id

Gets the current stomp session ID

# Description

(method):

    string Stomp::getSessionId()

:

    string stomp_get_session_id(resource $link)

Gets the current stomp session ID.

# Parameters

# Return Values

`string` session id on success.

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

var_dump($stomp->getSessionId());

/* close connection */
unset($stomp);

?>

    
```

    string(35) "ID:php.net-52873-1257291895530-4:14"

       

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

var_dump(stomp_get_session_id($link));

/* close connection */
stomp_close($link);

?>

    
```

    string(35) "ID:php.net-52873-1257291895530-4:14"

       

</div>
