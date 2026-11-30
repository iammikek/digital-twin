<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/getinstance.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::getInstance

Get the session singleton

# Description

    Yaf_Session Yaf_Session::getInstance()

Returns the singleton `Yaf_Session` instance, creating it if necessary. The session is started automatically on first access.

# Parameters

# Return Values

The `Yaf_Session` singleton instance, or `null` if the session could not be started.

# Examples

<div class="example">

<div class="title">

Yaf_Session::getInstance example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();
$session->set("user_id", 42);

// ... later, elsewhere in the application
$same = Yaf_Session::getInstance();

var_dump($same === $session);
var_dump($same->get("user_id"));
?>

   
```

    bool(true)
    int(42)

       

</div>

# See Also

Yaf_Session::start

Yaf_Session::get

Yaf_Session::set
