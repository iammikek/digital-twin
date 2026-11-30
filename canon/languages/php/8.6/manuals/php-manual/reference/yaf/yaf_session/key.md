<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::key

Get current session entry key

# Description

    mixed Yaf_Session::key()

Returns the key of the current session entry during iteration.

# Parameters

# Return Values

The key of the current session entry.

# Examples

<div class="example">

<div class="title">

Yaf_Session::key example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
$session->set("lang", "en");

for ($session->rewind(); $session->valid(); $session->next()) {
    echo $session->key(), " => ", var_export($session->current(), true), PHP_EOL;
}
?>

   
```

    user_id => 42
    lang => 'en'

       

</div>

# See Also

Yaf_Session::current

Yaf_Session::next

Yaf_Session::rewind

Yaf_Session::valid
