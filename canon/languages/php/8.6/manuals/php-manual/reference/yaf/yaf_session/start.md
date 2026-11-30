<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/start.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::start

Start the session

# Description

    Yaf_Session Yaf_Session::start()

Starts the session if it has not been started yet. This calls PHP's native session start mechanism. Calling this method multiple times is safe.

# Parameters

# Return Values

Returns the `Yaf_Session` instance.

# Examples

<div class="example">

<div class="title">

Yaf_Session::start example

</div>

```
<?php
// typically done once per request, e.g. in a bootstrap
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
echo $session->get("user_id");
?>

   
```

</div>

# See Also

Yaf_Session::getInstance
