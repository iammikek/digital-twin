<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/unset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::\_\_unset

Remove a session key

# Description

    void Yaf_Session::__unset(string $name)

Removes a session key and its value. This method is called when `unset()` is used on a session object property.

# Parameters

`name`  
The session key to remove.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::\_\_unset example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->user_id = 42;

// ... when the user logs out
unset($session->user_id);

var_dump(isset($session->user_id));
?>

   
```

    bool(false)

       

</div>

# See Also

Yaf_Session::del

Yaf_Session::offsetUnset
