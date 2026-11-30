<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/current.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::current

Get current session entry value

# Description

    mixed Yaf_Session::current()

Returns the value of the current session entry during iteration.

# Parameters

# Return Values

The value of the current session entry.

# Examples

<div class="example">

<div class="title">

Yaf_Session::current example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
$session->set("is_vip", true);

foreach ($session as $key => $value) {
    // Yaf_Session::current() yields each value while iterating
    echo "$key => ";
    var_dump($value);
}
?>

   
```

    user_id => int(42)
    is_vip => bool(true)

       

</div>

# See Also

Yaf_Session::key

Yaf_Session::next

Yaf_Session::rewind

Yaf_Session::valid
