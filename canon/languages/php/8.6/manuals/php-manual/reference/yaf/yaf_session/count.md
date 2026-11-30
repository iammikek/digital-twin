<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::count

Count session entries

# Description

    int Yaf_Session::count()

Returns the number of entries in the session.

# Parameters

# Return Values

The number of session entries as an integer.

# Examples

<div class="example">

<div class="title">

Yaf_Session::count example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
$session->set("cart_items", 3);

var_dump(count($session));
?>

   
```

    int(2)

       

</div>

# See Also

Yaf_Session::get

Yaf_Session::has
