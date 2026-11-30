<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/offsetexists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::offsetExists

Check if a session key exists (ArrayAccess)

# Description

    bool Yaf_Session::offsetExists(mixed $name)

Checks whether a session key exists. This method is an alias of Yaf_Session::has and is called when `isset()` is used with array syntax.

# Parameters

`name`  
The session key to check.

# Return Values

Returns `true` if the key exists, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Yaf_Session::offsetExists example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session["user_id"] = 42;

var_dump(isset($session["user_id"]));
var_dump(isset($session["user_name"]));
?>

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

Yaf_Session::has

Yaf_Session::offsetGet
