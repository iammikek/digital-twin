<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::valid

Check if current session position is valid

# Description

    bool Yaf_Session::valid()

Checks whether the current session iterator position is valid.

# Parameters

# Return Values

Returns `true` if the current position is valid, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Session::valid example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);

$session->rewind();
var_dump($session->valid());

$session->next();
// past the last entry, the position is no longer valid
var_dump($session->valid());
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Session::current

Yaf_Session::key

Yaf_Session::next

Yaf_Session::rewind
